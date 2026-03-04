# # # from django.shortcuts import render, redirect, get_object_or_404
# # # from .models import Item, Review, Order
# # # # --- CHANGE 1: Import CustomRegisterForm ---
# # # from .forms import ItemForm, ReviewForm, RentForm, CustomRegisterForm 
# # # from django.db.models import Q
# # # from django.contrib.auth import login
# # # from django.contrib.auth.decorators import login_required
# # # from django.core.mail import send_mail
# # # from django.conf import settings

# # # # --- HOME VIEW ---
# # # def home(request):
# # #     query = request.GET.get('q')
# # #     category_filter = request.GET.get('category')
# # #     items = Item.objects.all()

# # #     if query:
# # #         items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
# # #     if category_filter and category_filter != 'All':
# # #         items = items.filter(category=category_filter)

# # #     return render(request, 'home.html', {'items': items})

# # # # --- ADD ITEM ---
# # # @login_required
# # # def add_item(request):
# # #     if request.method == 'POST':
# # #         form = ItemForm(request.POST, request.FILES)
# # #         if form.is_valid():
# # #             item = form.save(commit=False)
# # #             item.seller = request.user
# # #             item.save()
# # #             return redirect('home')
# # #     else:
# # #         form = ItemForm()
# # #     return render(request, 'add_item.html', {'form': form})

# # # # --- ITEM DETAIL ---
# # # def item_detail(request, pk):
# # #     item = get_object_or_404(Item, pk=pk)
    
# # #     # Increment Views
# # #     item.views += 1
# # #     item.save()

# # #     # Handle Reviews
# # #     if request.method == 'POST' and request.user.is_authenticated:
# # #         form = ReviewForm(request.POST)
# # #         if form.is_valid():
# # #             review = form.save(commit=False)
# # #             review.item = item
# # #             review.user = request.user
# # #             review.save()
# # #             return redirect('item_detail', pk=pk)
# # #     else:
# # #         form = ReviewForm()

# # #     return render(request, 'detail.html', {'item': item, 'form': form})

# # # # --- REGISTER (UPDATED) ---
# # # def register(request):
# # #     if request.method == 'POST':
# # #         # --- CHANGE 2: Use CustomRegisterForm to capture Email ---
# # #         form = CustomRegisterForm(request.POST)
# # #         if form.is_valid():
# # #             user = form.save()
# # #             login(request, user)
# # #             return redirect('home')
# # #     else:
# # #         form = CustomRegisterForm()
# # #     return render(request, 'register.html', {'form': form})

# # # # --- DELETE ITEM ---
# # # @login_required
# # # def delete_item(request, pk):
# # #     item = get_object_or_404(Item, pk=pk)
# # #     if request.user == item.seller:
# # #         item.delete()
# # #     return redirect('home')

# # # # --- MY LISTINGS ---
# # # @login_required
# # # def my_listings(request):
# # #     items = Item.objects.filter(seller=request.user)
# # #     incoming_orders = Order.objects.filter(seller=request.user).order_by('-created_at')
# # #     return render(request, 'my_listings.html', {'items': items, 'incoming_orders': incoming_orders})

# # # # --- EDIT ITEM ---
# # # @login_required
# # # def edit_item(request, pk):
# # #     item = get_object_or_404(Item, pk=pk)
# # #     if request.user != item.seller:
# # #         return redirect('home')
# # #     if request.method == 'POST':
# # #         form = ItemForm(request.POST, request.FILES, instance=item)
# # #         if form.is_valid():
# # #             form.save()
# # #             return redirect('my_listings')
# # #     else:
# # #         form = ItemForm(instance=item)
# # #     return render(request, 'add_item.html', {'form': form})

# # # # --- BUY LOGIC ---
# # # @login_required
# # # def buy_item(request, pk):
# # #     item = get_object_or_404(Item, pk=pk)
    
# # #     # Create the Order
# # #     Order.objects.create(
# # #         item=item,
# # #         buyer=request.user,
# # #         seller=item.seller,
# # #         order_type='BUY',
# # #         status='PENDING'
# # #     )

# # #     # Email Seller
# # #     send_mail(
# # #         subject=f"🔔 New Buy Request: {item.name}",
# # #         message=f"Hi {item.seller.username},\n\n{request.user.username} wants to BUY your item '{item.name}'.\n\nPlease login to your dashboard to CONFIRM this order.",
# # #         from_email=settings.EMAIL_HOST_USER,
# # #         recipient_list=[item.seller.email],
# # #         fail_silently=False,
# # #     )

# # #     return render(request, 'order_success.html', {'item': item})

# # # # --- RENT LOGIC ---
# # # @login_required
# # # def rent_item(request, pk):
# # #     item = get_object_or_404(Item, pk=pk)

# # #     if request.method == 'POST':
# # #         form = RentForm(request.POST)
# # #         if form.is_valid():
# # #             Order.objects.create(
# # #                 item=item,
# # #                 buyer=request.user,
# # #                 seller=item.seller,
# # #                 order_type='RENT',
# # #                 status='PENDING',
# # #                 start_date=form.cleaned_data['start_date'],
# # #                 end_date=form.cleaned_data['end_date']
# # #             )

# # #             send_mail(
# # #                 subject=f"📅 New Rent Request: {item.name}",
# # #                 message=f"Hi {item.seller.username},\n\n{request.user.username} wants to RENT '{item.name}'.\n\nPlease login to confirm.",
# # #                 from_email=settings.EMAIL_HOST_USER,
# # #                 recipient_list=[item.seller.email],
# # #                 fail_silently=False,
# # #             )
# # #             return render(request, 'order_success.html', {'item': item})
# # #     else:
# # #         form = RentForm()

# # #     return render(request, 'rent_form.html', {'form': form, 'item': item})

# # # # --- CONFIRM ORDER LOGIC ---
# # # @login_required
# # # def confirm_order(request, order_id):
# # #     order = get_object_or_404(Order, id=order_id)
    
# # #     if request.user != order.seller:
# # #         return redirect('home')
        
# # #     order.status = 'CONFIRMED'
# # #     order.save()
    
# # #     send_mail(
# # #         subject=f"✅ Order Confirmed: {order.item.name}",
# # #         message=f"Hi {order.buyer.username},\n\nGreat news! {order.seller.username} has CONFIRMED your order for '{order.item.name}'.\n\nYou can now contact them at {order.seller.email}.",
# # #         from_email=settings.EMAIL_HOST_USER,
# # #         recipient_list=[order.buyer.email],
# # #         fail_silently=False,
# # #     )
    
# # #     return redirect('my_listings')

# # from django.shortcuts import render, redirect, get_object_or_404
# # from .models import Item, Review, Order
# # from .forms import ItemForm, ReviewForm, RentForm, CustomRegisterForm 
# # from django.db.models import Q
# # from django.contrib.auth import login
# # from django.contrib.auth.decorators import login_required
# # from django.core.mail import send_mail
# # from django.conf import settings
# # from django.contrib import messages

# # # --- HOME VIEW ---
# # def home(request):
# #     query = request.GET.get('q')
# #     category_filter = request.GET.get('category')
# #     items = Item.objects.all()

# #     if query:
# #         items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
# #     if category_filter and category_filter != 'All':
# #         items = items.filter(category=category_filter)

# #     return render(request, 'home.html', {'items': items})

# # # --- ADD ITEM ---
# # @login_required
# # def add_item(request):
# #     if request.method == 'POST':
# #         form = ItemForm(request.POST, request.FILES)
# #         if form.is_valid():
# #             item = form.save(commit=False)
# #             item.seller = request.user
# #             item.save()
# #             return redirect('home')
# #     else:
# #         form = ItemForm()
# #     return render(request, 'add_item.html', {'form': form})

# # # --- ITEM DETAIL ---
# # def item_detail(request, pk):
# #     item = get_object_or_404(Item, pk=pk)
    
# #     # Increment Views
# #     item.views += 1
# #     item.save()

# #     # Handle Reviews
# #     if request.method == 'POST' and request.user.is_authenticated:
# #         form = ReviewForm(request.POST)
# #         if form.is_valid():
# #             review = form.save(commit=False)
# #             review.item = item
# #             review.user = request.user
# #             review.save()
# #             return redirect('item_detail', pk=pk)
# #     else:
# #         form = ReviewForm()

# #     return render(request, 'detail.html', {'item': item, 'form': form})

# # # --- REGISTER ---
# # def register(request):
# #     if request.method == 'POST':
# #         form = CustomRegisterForm(request.POST)
# #         if form.is_valid():
# #             user = form.save()
# #             login(request, user)
# #             return redirect('home')
# #     else:
# #         form = CustomRegisterForm()
# #     return render(request, 'register.html', {'form': form})

# # # --- DELETE ITEM ---
# # @login_required
# # def delete_item(request, pk):
# #     item = get_object_or_404(Item, pk=pk)
# #     if request.user == item.seller:
# #         item.delete()
# #     return redirect('home')

# # # --- MY LISTINGS ---
# # @login_required
# # def my_listings(request):
# #     items = Item.objects.filter(seller=request.user)
# #     incoming_orders = Order.objects.filter(seller=request.user).order_by('-created_at')
# #     return render(request, 'my_listings.html', {'items': items, 'incoming_orders': incoming_orders})

# # # --- EDIT ITEM ---
# # @login_required
# # def edit_item(request, pk):
# #     item = get_object_or_404(Item, pk=pk)
# #     if request.user != item.seller:
# #         return redirect('home')
# #     if request.method == 'POST':
# #         form = ItemForm(request.POST, request.FILES, instance=item)
# #         if form.is_valid():
# #             form.save()
# #             return redirect('my_listings')
# #     else:
# #         form = ItemForm(instance=item)
# #     return render(request, 'add_item.html', {'form': form})

# # # --- BUY LOGIC ---
# # @login_required
# # def buy_item(request, pk):
# #     item = get_object_or_404(Item, pk=pk)
    
# #     # Create the Order
# #     Order.objects.create(
# #         item=item,
# #         buyer=request.user,
# #         seller=item.seller,
# #         order_type='BUY',
# #         status='PENDING'
# #     )

# #     # Try to send email, but don't crash if it fails
# #     try:
# #         send_mail(
# #             subject=f"🔔 New Buy Request: {item.name}",
# #             message=f"Hi {item.seller.username},\n\n{request.user.username} wants to BUY your item '{item.name}'.\n\nPlease login to your dashboard to CONFIRM this order.",
# #             from_email=settings.EMAIL_HOST_USER,
# #             recipient_list=[item.seller.email],
# #             fail_silently=False,
# #         )
# #     except Exception as e:
# #         # Email failed, but order was still created
# #         print(f"Email failed to send: {e}")
# #         messages.warning(request, "Order created but email notification failed. Please contact the seller directly.")

# #     return render(request, 'order_success.html', {'item': item})

# # # --- RENT LOGIC ---
# # @login_required
# # def rent_item(request, pk):
# #     item = get_object_or_404(Item, pk=pk)

# #     if request.method == 'POST':
# #         form = RentForm(request.POST)
# #         if form.is_valid():
# #             Order.objects.create(
# #                 item=item,
# #                 buyer=request.user,
# #                 seller=item.seller,
# #                 order_type='RENT',
# #                 status='PENDING',
# #                 start_date=form.cleaned_data['start_date'],
# #                 end_date=form.cleaned_data['end_date']
# #             )

# #             # Try to send email, but don't crash if it fails
# #             try:
# #                 send_mail(
# #                     subject=f"📅 New Rent Request: {item.name}",
# #                     message=f"Hi {item.seller.username},\n\n{request.user.username} wants to RENT '{item.name}'.\n\nPlease login to confirm.",
# #                     from_email=settings.EMAIL_HOST_USER,
# #                     recipient_list=[item.seller.email],
# #                     fail_silently=False,
# #                 )
# #             except Exception as e:
# #                 print(f"Email failed to send: {e}")
# #                 messages.warning(request, "Rental request created but email notification failed.")
            
# #             return render(request, 'order_success.html', {'item': item})
# #     else:
# #         form = RentForm()

# #     return render(request, 'rent_form.html', {'form': form, 'item': item})

# # # --- CONFIRM ORDER LOGIC ---
# # @login_required
# # def confirm_order(request, order_id):
# #     order = get_object_or_404(Order, id=order_id)
    
# #     if request.user != order.seller:
# #         return redirect('home')
        
# #     order.status = 'CONFIRMED'
# #     order.save()
    
# #     # Try to send email, but don't crash if it fails
# #     try:
# #         send_mail(
# #             subject=f"✅ Order Confirmed: {order.item.name}",
# #             message=f"Hi {order.buyer.username},\n\nGreat news! {order.seller.username} has CONFIRMED your order for '{order.item.name}'.\n\nYou can now contact them at {order.seller.email}.",
# #             from_email=settings.EMAIL_HOST_USER,
# #             recipient_list=[order.buyer.email],
# #             fail_silently=False,
# #         )
# #     except Exception as e:
# #         print(f"Email failed to send: {e}")
# #         messages.success(request, "Order confirmed! (Email notification failed)")
# #         return redirect('my_listings')
    
# #     messages.success(request, "Order confirmed and buyer notified!")
# #     return redirect('my_listings')
# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Item, Review, Order
# from .forms import ItemForm, ReviewForm, RentForm, CustomRegisterForm 
# from django.db.models import Q
# from django.contrib.auth import login
# from django.contrib.auth.decorators import login_required
# from django.core.mail import send_mail
# from django.conf import settings
# from django.contrib import messages

# # --- HOME VIEW ---
# def home(request):
#     query = request.GET.get('q')
#     category_filter = request.GET.get('category')
#     items = Item.objects.all()

#     if query:
#         items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
#     if category_filter and category_filter != 'All':
#         items = items.filter(category=category_filter)

#     return render(request, 'home.html', {'items': items})

# # --- ADD ITEM ---
# @login_required
# def add_item(request):
#     if request.method == 'POST':
#         form = ItemForm(request.POST, request.FILES)
#         if form.is_valid():
#             item = form.save(commit=False)
#             item.seller = request.user
#             item.save()
#             return redirect('home')
#     else:
#         form = ItemForm()
#     return render(request, 'add_item.html', {'form': form})

# # --- ITEM DETAIL ---
# def item_detail(request, pk):
#     item = get_object_or_404(Item, pk=pk)
    
#     # Increment Views
#     item.views += 1
#     item.save()

#     # Handle Reviews
#     if request.method == 'POST' and request.user.is_authenticated:
#         form = ReviewForm(request.POST)
#         if form.is_valid():
#             review = form.save(commit=False)
#             review.item = item
#             review.user = request.user
#             review.save()
#             return redirect('item_detail', pk=pk)
#     else:
#         form = ReviewForm()

#     return render(request, 'detail.html', {'item': item, 'form': form})

# # --- REGISTER ---
# def register(request):
#     if request.method == 'POST':
#         form = CustomRegisterForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = CustomRegisterForm()
#     return render(request, 'register.html', {'form': form})

# # --- DELETE ITEM ---
# @login_required
# def delete_item(request, pk):
#     item = get_object_or_404(Item, pk=pk)
#     if request.user == item.seller:
#         item.delete()
#     return redirect('home')

# # --- MY LISTINGS ---
# @login_required
# def my_listings(request):
#     items = Item.objects.filter(seller=request.user)
#     incoming_orders = Order.objects.filter(seller=request.user).order_by('-created_at')
#     return render(request, 'my_listings.html', {'items': items, 'incoming_orders': incoming_orders})

# # --- EDIT ITEM ---
# @login_required
# def edit_item(request, pk):
#     item = get_object_or_404(Item, pk=pk)
#     if request.user != item.seller:
#         return redirect('home')
#     if request.method == 'POST':
#         form = ItemForm(request.POST, request.FILES, instance=item)
#         if form.is_valid():
#             form.save()
#             return redirect('my_listings')
#     else:
#         form = ItemForm(instance=item)
#     return render(request, 'add_item.html', {'form': form})

# # --- BUY LOGIC ---
# @login_required
# def buy_item(request, pk):
#     item = get_object_or_404(Item, pk=pk)
    
#     # Create the Order
#     Order.objects.create(
#         item=item,
#         buyer=request.user,
#         seller=item.seller,
#         order_type='BUY',
#         status='PENDING'
#     )

#     # Try to send email, but don't crash if it fails
#     try:
#         send_mail(
#             subject=f"🔔 New Buy Request: {item.name}",
#             message=f"Hi {item.seller.username},\n\n{request.user.username} wants to BUY your item '{item.name}'.\n\nPlease login to your dashboard to CONFIRM this order.",
#             from_email=settings.EMAIL_HOST_USER,
#             recipient_list=[item.seller.email],
#             fail_silently=False,
#         )
#     except Exception as e:
#         # Email failed, but order was still created
#         print(f"Email failed to send: {e}")
#         messages.warning(request, "Order created but email notification failed. Please contact the seller directly.")

#     return render(request, 'order_success.html', {'item': item})

# # --- RENT LOGIC ---
# @login_required
# def rent_item(request, pk):
#     item = get_object_or_404(Item, pk=pk)

#     if request.method == 'POST':
#         form = RentForm(request.POST)
#         if form.is_valid():
#             Order.objects.create(
#                 item=item,
#                 buyer=request.user,
#                 seller=item.seller,
#                 order_type='RENT',
#                 status='PENDING',
#                 start_date=form.cleaned_data['start_date'],
#                 end_date=form.cleaned_data['end_date']
#             )

#             # Try to send email, but don't crash if it fails
#             try:
#                 send_mail(
#                     subject=f"📅 New Rent Request: {item.name}",
#                     message=f"Hi {item.seller.username},\n\n{request.user.username} wants to RENT '{item.name}'.\n\nPlease login to confirm.",
#                     from_email=settings.EMAIL_HOST_USER,
#                     recipient_list=[item.seller.email],
#                     fail_silently=False,
#                 )
#             except Exception as e:
#                 print(f"Email failed to send: {e}")
#                 messages.warning(request, "Rental request created but email notification failed.")
            
#             return render(request, 'order_success.html', {'item': item})
#     else:
#         form = RentForm()

#     return render(request, 'rent_form.html', {'form': form, 'item': item})

# # --- CONFIRM ORDER LOGIC ---
# @login_required
# def confirm_order(request, order_id):
#     order = get_object_or_404(Order, id=order_id)
    
#     if request.user != order.seller:
#         return redirect('home')
        
#     order.status = 'CONFIRMED'
#     order.save()
    
#     # NEW: Mark item as SOLD/UNAVAILABLE when BUY order is confirmed
#     if order.order_type == 'BUY':
#         order.item.is_available = False
#         order.item.save()
    
#     # Try to send email, but don't crash if it fails
#     try:
#         send_mail(
#             subject=f"✅ Order Confirmed: {order.item.name}",
#             message=f"Hi {order.buyer.username},\n\nGreat news! {order.seller.username} has CONFIRMED your order for '{order.item.name}'.\n\nYou can now contact them at {order.seller.email}.",
#             from_email=settings.EMAIL_HOST_USER,
#             recipient_list=[order.buyer.email],
#             fail_silently=False,
#         )
#     except Exception as e:
#         print(f"Email failed to send: {e}")
#         messages.success(request, "Order confirmed! (Email notification failed)")
#         return redirect('my_listings')
    
#     messages.success(request, "Order confirmed and buyer notified!")
#     return redirect('my_listings')
from django.shortcuts import render, redirect, get_object_or_404
from .models import Item, Review, Order
from .forms import ItemForm, ReviewForm, RentForm, CustomRegisterForm 
from django.db.models import Q
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

# --- HOME VIEW ---
def home(request):
    query = request.GET.get('q')
    category_filter = request.GET.get('category')
    items = Item.objects.all()

    # Auto-update availability for rented items
    for item in items:
        item.check_availability()

    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query))
    
    if category_filter and category_filter != 'All':
        items = items.filter(category=category_filter)

    return render(request, 'home.html', {'items': items})

# --- ADD ITEM ---
@login_required
def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            return redirect('home')
    else:
        form = ItemForm()
    return render(request, 'add_item.html', {'form': form})

# --- ITEM DETAIL ---
def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    # Check and update availability
    item.check_availability()
    
    # Increment Views
    item.views += 1
    item.save()

    # Handle Reviews
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.item = item
            review.user = request.user
            review.save()
            return redirect('item_detail', pk=pk)
    else:
        form = ReviewForm()

    return render(request, 'detail.html', {'item': item, 'form': form})

# --- REGISTER ---
def register(request):
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomRegisterForm()
    return render(request, 'register.html', {'form': form})

# --- DELETE ITEM ---
@login_required
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user == item.seller:
        item.delete()
    return redirect('home')

# --- MY LISTINGS ---
@login_required
def my_listings(request):
    items = Item.objects.filter(seller=request.user)
    
    # Update availability for all items
    for item in items:
        item.check_availability()
    
    incoming_orders = Order.objects.filter(seller=request.user).order_by('-created_at')
    return render(request, 'my_listings.html', {'items': items, 'incoming_orders': incoming_orders})

# --- EDIT ITEM ---
@login_required
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user != item.seller:
        return redirect('home')
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('my_listings')
    else:
        form = ItemForm(instance=item)
    return render(request, 'add_item.html', {'form': form})

# --- BUY LOGIC ---
@login_required
def buy_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    # Check if item is available
    item.check_availability()
    
    if not item.is_available:
        messages.error(request, "Sorry, this item is no longer available.")
        return redirect('item_detail', pk=pk)
    
    # Create the Order
    Order.objects.create(
        item=item,
        buyer=request.user,
        seller=item.seller,
        order_type='BUY',
        status='PENDING'
    )

    # Try to send email, but don't crash if it fails
    try:
        send_mail(
            subject=f"🔔 New Buy Request: {item.name}",
            message=f"Hi {item.seller.username},\n\n{request.user.username} wants to BUY your item '{item.name}'.\n\nPlease login to your dashboard to CONFIRM this order.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[item.seller.email],
            fail_silently=False,
        )
    except Exception as e:
        # Email failed, but order was still created
        print(f"Email failed to send: {e}")
        messages.warning(request, "Order created but email notification failed. Please contact the seller directly.")

    return render(request, 'order_success.html', {'item': item})

# --- RENT LOGIC ---
@login_required
def rent_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    # Check if item is available
    item.check_availability()
    
    if not item.is_available:
        messages.error(request, f"Sorry, this item is currently rented until {item.rented_until}.")
        return redirect('item_detail', pk=pk)

    if request.method == 'POST':
        form = RentForm(request.POST)
        if form.is_valid():
            Order.objects.create(
                item=item,
                buyer=request.user,
                seller=item.seller,
                order_type='RENT',
                status='PENDING',
                start_date=form.cleaned_data['start_date'],
                end_date=form.cleaned_data['end_date']
            )

            # Try to send email, but don't crash if it fails
            try:
                send_mail(
                    subject=f"📅 New Rent Request: {item.name}",
                    message=f"Hi {item.seller.username},\n\n{request.user.username} wants to RENT '{item.name}' from {form.cleaned_data['start_date']} to {form.cleaned_data['end_date']}.\n\nPlease login to confirm.",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[item.seller.email],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Email failed to send: {e}")
                messages.warning(request, "Rental request created but email notification failed.")
            
            return render(request, 'order_success.html', {'item': item})
    else:
        form = RentForm()

    return render(request, 'rent_form.html', {'form': form, 'item': item})

# --- CONFIRM ORDER LOGIC ---
@login_required
def confirm_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    if request.user != order.seller:
        return redirect('home')
        
    order.status = 'CONFIRMED'
    order.save()
    
    # Mark item as unavailable based on order type
    if order.order_type == 'BUY':
        # Sold permanently
        order.item.is_available = False
        order.item.is_rented = False
        order.item.save()
        
    elif order.order_type == 'RENT':
        # Rented temporarily - mark with end date
        order.item.is_available = False
        order.item.is_rented = True
        order.item.rented_until = order.end_date
        order.item.save()
    
    # Try to send email, but don't crash if it fails
    try:
        if order.order_type == 'BUY':
            email_msg = f"Hi {order.buyer.username},\n\nGreat news! {order.seller.username} has CONFIRMED your BUY order for '{order.item.name}'.\n\nYou can now contact them at {order.seller.email}."
        else:
            email_msg = f"Hi {order.buyer.username},\n\nGreat news! {order.seller.username} has CONFIRMED your RENTAL for '{order.item.name}' from {order.start_date} to {order.end_date}.\n\nYou can now contact them at {order.seller.email}."
        
        send_mail(
            subject=f"✅ Order Confirmed: {order.item.name}",
            message=email_msg,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[order.buyer.email],
            fail_silently=False,
        )
    except Exception as e:
        print(f"Email failed to send: {e}")
        messages.success(request, "Order confirmed! (Email notification failed)")
        return redirect('my_listings')
    
    messages.success(request, "Order confirmed and buyer notified!")
    return redirect('my_listings')