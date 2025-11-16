from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import Partner, PartnerProduct, PartnerType, Director, Address, ProductType, MaterialType
from django.contrib import messages
import math


def calculate_material_required(product_type_id, material_type_id, product_quantity, param1, param2):
    """
    Расчет количества материала для производства с учетом брака
    Возвращает: количество материала или -1 при ошибке
    """
    try:
        # Проверка корректности входных данных
        if (product_quantity <= 0 or param1 <= 0 or param2 <= 0 or
                not isinstance(product_quantity, int)):
            return -1

        # Получение коэффициента типа продукции
        product_type = ProductType.objects.get(id_product_type=product_type_id)
        product_coefficient = product_type.coefficient

        # Получение процента брака материала
        material_type = MaterialType.objects.get(id_material_type=material_type_id)
        defect = material_type.defect
        material_per_unit = param1 * param2 * product_coefficient

        # Общее количество без учета брака
        total_material = material_per_unit * product_quantity

        # Учет брака: увеличение количества на процент брака
        material_with_defect = total_material / (1 - defect / 100)

        # Округление в большую сторону для достаточного количества
        return math.ceil(material_with_defect)

    except (ProductType.DoesNotExist, MaterialType.DoesNotExist, ValueError, ZeroDivisionError):
        return -1


def partners_list(request):
    """
    Главная страница: список партнеров и расчет материала
    """
    # Обработка расчета материала (POST запрос)
    if request.method == 'POST' and 'calculate_material' in request.POST:
        try:
            product_type_id = int(request.POST.get('product_type'))
            material_type_id = int(request.POST.get('material_type'))
            product_quantity = int(request.POST.get('product_quantity'))
            param1 = float(request.POST.get('param1'))
            param2 = float(request.POST.get('param2'))

            result = calculate_material_required(
                product_type_id, material_type_id, product_quantity, param1, param2
            )

            if result == -1:
                messages.error(request, 'Ошибка в расчетах. Проверьте введенные данные.')
            else:
                messages.success(request, f'Необходимое количество материала: {result} единиц')

        except (ValueError, TypeError):
            messages.error(request, 'Ошибка ввода данных. Проверьте правильность введенных значений.')

    # Подготовка данных партнеров
    partners = Partner.objects.all().select_related('partner_type', 'director', 'address')

    partners_data = []
    for partner in partners:
        # Суммируем все продажи партнера
        total_sales = PartnerProduct.objects.filter(
            partner=partner
        ).aggregate(total=Sum('product_quantity'))['total'] or 0

        # Система скидок в зависимости от объема продаж
        if total_sales >= 300000:
            discount = 15
        elif total_sales >= 50000:
            discount = 10
        elif total_sales >= 10000:
            discount = 5
        else:
            discount = 0

        partners_data.append({
            'partner': partner,
            'discount': discount
        })

    # Данные для выпадающих списков формы
    product_types = ProductType.objects.all()
    material_types = MaterialType.objects.all()

    context = {
        'partners_data': partners_data,
        'product_types': product_types,
        'material_types': material_types,
    }
    return render(request, 'partners_list.html', context)


def partner_edit(request, partner_id=None):
    """
    Добавление или редактирование партнера
    partner_id=None - новый партнер, partner_id=число - редактирование
    """
    partner = None
    if partner_id:
        try:
            partner = Partner.objects.get(id_partner=partner_id)
        except Partner.DoesNotExist:
            messages.error(request, 'Партнер не найден')
            return redirect('partners_list')

    # Данные для выпадающих списков формы
    partner_types = PartnerType.objects.all()
    directors = Director.objects.all()
    addresses = Address.objects.all()

    if request.method == 'POST':
        try:
            # Получение данных из формы
            name = request.POST.get('name')
            partner_type_id = request.POST.get('partner_type')
            director_id = request.POST.get('director')
            phone = request.POST.get('phone')
            email = request.POST.get('email')
            address_id = request.POST.get('address')
            rating = request.POST.get('rating', 0)
            inn = request.POST.get('inn')

            # Проверка обязательных полей
            if not all([name, partner_type_id, director_id, address_id]):
                messages.error(request, 'Заполните все обязательные поля')
                return redirect('partner_edit', partner_id=partner_id)

            if inn and len(inn) != 10:
                messages.error(request, 'ИНН должен содержать 10 символов')
                return redirect('partner_edit', partner_id=partner_id)

            if partner:
                # Редактирование существующего партнера
                partner.name = name
                partner.partner_type_id = partner_type_id
                partner.director_id = director_id
                partner.phone = phone
                partner.email = email
                partner.address_id = address_id
                partner.rating = rating
                partner.inn = inn
                partner.save()
                messages.success(request, 'Данные партнера успешно обновлены')
            else:
                # Создание нового партнера
                Partner.objects.create(
                    name=name,
                    partner_type_id=partner_type_id,
                    director_id=director_id,
                    phone=phone,
                    email=email,
                    address_id=address_id,
                    rating=rating,
                    inn=inn
                )
                messages.success(request, 'Партнер успешно добавлен')

            return redirect('partners_list')

        except Exception as e:
            messages.error(request, f'Ошибка при сохранении: {str(e)}')

    context = {
        'partner': partner,
        'partner_types': partner_types,
        'directors': directors,
        'addresses': addresses,
    }
    return render(request, 'partner_edit.html', context)


def sales_history(request, partner_id):
    """
    Просмотр истории продаж конкретного партнера
    """
    try:
        partner = Partner.objects.get(id_partner=partner_id)
        sales = PartnerProduct.objects.filter(partner=partner)
        return render(request, 'sales_history.html', {'partner': partner, 'sales': sales})
    except Partner.DoesNotExist:
        messages.error(request, 'Партнер не найден')
        return redirect('partners_list')