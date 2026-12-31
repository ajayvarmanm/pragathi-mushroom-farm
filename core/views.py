
from django.shortcuts import render, redirect
from django.contrib import messages
from django.urls import reverse

from django.shortcuts import get_object_or_404
from .models import ProductOrder
from .forms import ContactForm
from .models import (
    GalleryImage,
    FranchiseApplication,
    CallbackRequest,
    JobApplication,
)


# =====================================================
# BASIC WEBSITE PAGES
# =====================================================

def home(request):
    return render(request, 'core/home.html')


def about(request):
    return render(request, 'core/about.html')


def products(request):
    return render(request, 'core/products.html')


def gallery(request):
    images = GalleryImage.objects.filter(is_active=True)

    return render(request, 'core/gallery.html', {
        'gallery_images': images,
    })


def why_us(request):
    return render(request, 'core/why-us.html')


def team(request):
    return render(request, 'core/team.html')


def varieties(request):
    return render(request, 'core/varieties.html')


def process(request):
    return render(request, 'core/process.html')


# =====================================================
# MUSHROOM DETAIL PAGE DATA
# =====================================================

MUSHROOM_DETAILS = {

    # -------------------------------------------------
    # 1. OYSTER MUSHROOM
    # -------------------------------------------------

    'oyster': {
        'title': 'Oyster Mushroom',
        'short_title': 'Oyster Mushroom',
        'badge': 'Gourmet & Delicate',
        'image': 'images/mushrooms/oyster.jpg',

        'description': (
            'Features a fan-shaped cap with a soft, velvety '
            'texture and subtly sweet, nutty undertones. '
            'Outstanding in stir-fries and pasta.'
        ),

        'about': (
            'Oyster mushrooms (genus Pleurotus) are highly '
            'nutritious, fan-shaped fungi celebrated for their '
            'mild, nutty, seafood-like flavor and velvety texture. '
            'Known locally in India as Dhingri, they are the third '
            'most cultivated mushroom globally. They are packed '
            'with protein, fiber, B-vitamins, and antioxidants, '
            'and are completely vegan.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-tint',
                'title': 'Lowers Cholesterol',
                'description': (
                    'Naturally contains statins that promote '
                    'healthy blood lipid profiles.'
                ),
            },
            {
                'icon': 'fas fa-star',
                'title': 'Rich in Niacin',
                'description': (
                    'Provides Vitamin B3 essential for nervous '
                    'system and digestive wellness.'
                ),
            },
            {
                'icon': 'fas fa-dumbbell',
                'title': 'High Protein Ratio',
                'description': (
                    'Offers dynamic protein absorption compared '
                    'to standard green vegetables.'
                ),
            },
        ],

        'nutrition_title': 'Nutritional Value (Per 100g)',

        'nutrition': [
            {'name': 'Protein', 'amount': '3.3g'},
            {'name': 'Dietary Fiber', 'amount': '2.3g'},
            {'name': 'Iron', 'amount': '1.3mg'},
            {'name': 'Antioxidants', 'amount': 'VERY HIGH'},
        ],
    },

    # -------------------------------------------------
    # 2. BUTTON MUSHROOM
    # -------------------------------------------------

    'button': {
        'title': 'Button Mushroom',
        'short_title': 'Button Mushroom',
        'badge': 'Popular Daily Culinary',
        'image': 'images/mushrooms/button.jpg',

        'description': (
            'The classic white mushroom with a crisp texture '
            'and mild, versatile taste. Perfect for daily '
            'cooking, sautés, and soups.'
        ),

        'about': (
            'Button mushrooms (Agaricus bisporus) are the most '
            'popular, widely cultivated, and consumed edible '
            'fungi in the world, known for their smooth white '
            'caps, mild flavor, and meaty texture. They are low '
            'in calories yet rich in protein, antioxidants, '
            'and B vitamins.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-heart',
                'title': 'Heart Friendly',
                'description': (
                    'Low sodium and zero fat make it ideal '
                    'for maintaining blood pressure.'
                ),
            },
            {
                'icon': 'fas fa-shield-alt',
                'title': 'Immune Health',
                'description': (
                    'Contains ergothioneine, a powerful '
                    'antioxidant that combats inflammation.'
                ),
            },
            {
                'icon': 'fas fa-weight',
                'title': 'Weight Control',
                'description': (
                    'Very low in calories (only 22 kcal/100g) '
                    'while staying nutrient dense.'
                ),
            },
        ],

        'nutrition_title': 'Nutritional Value (Per 100g)',

        'nutrition': [
            {'name': 'Protein', 'amount': '3.1g'},
            {'name': 'Dietary Fiber', 'amount': '1.0g'},
            {'name': 'Potassium', 'amount': '318mg'},
            {'name': 'Antioxidants', 'amount': 'HIGH'},
        ],
    },

    # -------------------------------------------------
    # 3. MILKY MUSHROOM
    # -------------------------------------------------

    'milky': {
        'title': 'Milky Mushroom',
        'short_title': 'Milky Mushroom',
        'badge': 'Tropical & Meaty',
        'image': 'images/mushrooms/Milky.jpg',

        'description': (
            'Thrives in warm tropical climates. Known for its '
            'thick white stems, excellent shelf life, and '
            'robust, firm culinary texture.'
        ),

        'about': (
            'A milky mushroom is a robust, edible mushroom '
            'native to India that thrives in hot and humid '
            'weather, known for its milk-white color, meaty '
            'texture, and long shelf life. Scientifically named '
            'Calocybe indica, it is one of the main commercial '
            'mushrooms grown in tropical and subtropical regions.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-seedling',
                'title': 'High Fiber Content',
                'description': (
                    'Promotes gut health, digestion, and '
                    'prolonged satiety.'
                ),
            },
            {
                'icon': 'fas fa-sun',
                'title': 'Vitamin D Enrichment',
                'description': (
                    'Natural solar exposure during growth gives '
                    'it high bioavailable Vitamin D.'
                ),
            },
            {
                'icon': 'fas fa-clock',
                'title': 'Longer Freshness',
                'description': (
                    'Naturally higher shelf life compared to '
                    'fragile cold-climate mushrooms.'
                ),
            },
        ],

        'nutrition_title': 'Nutritional Value (Per 100g)',

        'nutrition': [
            {'name': 'Protein', 'amount': '2.7g'},
            {'name': 'Dietary Fiber', 'amount': '3.4g'},
            {'name': 'Calcium', 'amount': '21mg'},
            {'name': 'Antioxidants', 'amount': 'HIGH'},
        ],
    },

    # -------------------------------------------------
    # 4. SHIITAKE MUSHROOM
    # -------------------------------------------------

    'shiitake': {
        'title': 'Shiitake Mushroom',
        'short_title': 'Shiitake Mushroom',
        'badge': 'Rich Umami Flavor',
        'image': 'images/mushrooms/Shiitake.jpg',

        'description': (
            'World-renowned East Asian mushroom with a dark '
            'umbrella cap. Packed with smoky, intense umami '
            'depth and medicinal value.'
        ),

        'about': (
            'The shiitake mushroom (Lentinula edodes) is a '
            'popular edible and medicinal fungus native to '
            'East Asia known for its rich, savory umami flavor, '
            'fleshy caps, and health-supporting nutrients like '
            'B vitamins, copper, and active polysaccharides.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-shield-alt',
                'title': 'Lentinan Boost',
                'description': (
                    'Stimulates white blood cell activity to '
                    'defend against cellular stress.'
                ),
            },
            {
                'icon': 'fas fa-heartbeat',
                'title': 'Eritadenine Benefit',
                'description': (
                    'Naturally supports arterial health and '
                    'reduces compound absorption in blood.'
                ),
            },
            {
                'icon': 'fas fa-star',
                'title': 'Skin Radiance',
                'description': (
                    'Rich zinc and selenium boost collagen '
                    'integrity and skin vitality.'
                ),
            },
        ],

        'nutrition_title': 'Nutritional Value (Per 100g)',

        'nutrition': [
            {'name': 'Protein', 'amount': '2.2g'},
            {'name': 'Dietary Fiber', 'amount': '2.5g'},
            {'name': 'Copper', 'amount': '0.9mg'},
            {'name': 'Antioxidants', 'amount': 'EXTREME'},
        ],
    },

    # -------------------------------------------------
    # 5. LION'S MANE
    # -------------------------------------------------

    'mane': {
        'title': "Lion's Mane",
        'short_title': "Lion's Mane",
        'badge': 'Natural Nootropic',
        'image': 'images/mushrooms/Mane.jpg',

        'description': (
            'Instantly recognizable by its icicle-like white '
            'strands. Celebrated for cognitive enhancement, '
            'mental clarity, and seafood-like flavor.'
        ),

        'about': (
            "Lion's mane mushroom is a large, white, shaggy "
            "fungus (Hericium erinaceus) that resembles a "
            "lion's mane, valued for both brain health support "
            'and culinary uses. It is known to potentially '
            'improve memory, reduce mild anxiety, and support '
            'nerve growth.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-brain',
                'title': 'Stimulates NGF',
                'description': (
                    'Stimulates Nerve Growth Factor synthesis '
                    'required for neuron health.'
                ),
            },
            {
                'icon': 'fas fa-lightbulb',
                'title': 'Focus & Memory',
                'description': (
                    'Improves mental concentration and lowers '
                    'brain fog without caffeine jitters.'
                ),
            },
            {
                'icon': 'fas fa-utensils',
                'title': 'Culinary Delicacy',
                'description': (
                    'Provides a stringy, juicy texture very '
                    'similar to fresh seafood.'
                ),
            },
        ],

        'nutrition_title': 'Nutritional Value (Per 100g)',

        'nutrition': [
            {'name': 'Protein', 'amount': '2.5g'},
            {'name': 'Dietary Fiber', 'amount': '4.0g'},
            {'name': 'Hericenones', 'amount': 'Active'},
            {'name': 'Neuro-Protection', 'amount': 'HIGH'},
        ],
    },

    # -------------------------------------------------
    # 6. REISHI MUSHROOM
    # -------------------------------------------------

    'reishi': {
        'title': 'Reishi Mushroom',
        'short_title': 'Reishi Mushroom',
        'badge': 'Mushroom of Immortality',
        'image': 'images/mushrooms/Reishi.jpg',

        'description': (
            'A legendary medicinal fungus known for stress '
            'adaptation, restful sleep, and deep cellular '
            'immune fortification.'
        ),

        'about': (
            'The reishi mushroom (Ganoderma lucidum), also '
            'known as lingzhi, is a woody, glossy fungus famous '
            'for boosting the immune system, reducing stress, '
            'and fighting fatigue.'
        ),

        'benefits': [
            {
                'icon': 'fas fa-spa',
                'title': 'Adaptogenic Calm',
                'description': (
                    'Helps the body buffer stress signals and '
                    'balance cortisol levels.'
                ),
            },
            {
                'icon': 'fas fa-moon',
                'title': 'Sleep Optimization',
                'description': (
                    'Promotes deep REM sleep cycles without '
                    'causing morning drowsiness.'
                ),
            },
            {
                'icon': 'fas fa-dna',
                'title': 'Triterpenoid Complex',
                'description': (
                    'Unique organic compounds offer potent '
                    'anti-allergic and anti-inflammatory action.'
                ),
            },
        ],

        'nutrition_title': 'Bioactive Value (Powder Extract Per 100g)',

        'nutrition': [
            {'name': 'Beta-Glucans', 'amount': '> 30%'},
            {'name': 'Triterpenes', 'amount': '> 3.5%'},
            {'name': 'Polysaccharides', 'amount': 'Rich'},
            {'name': 'Adaptogenic Power', 'amount': 'MAXIMUM'},
        ],
    },
}


# =====================================================
# SHARED MUSHROOM DETAIL VIEW
# =====================================================

def mushroom_detail(request, mushroom_key):

    mushroom = MUSHROOM_DETAILS.get(mushroom_key)

    if mushroom is None:
        return redirect('core:varieties')

    context = {
        'mushroom': mushroom,
    }

    return render(
        request,
        'core/mushroom_detail.html',
        context
    )


# =====================================================
# INDIVIDUAL MUSHROOM URL VIEWS
# Keep existing function names for urls.py
# =====================================================

def oyster(request):
    return mushroom_detail(request, 'oyster')


def button(request):
    return mushroom_detail(request, 'button')


def milky(request):
    return mushroom_detail(request, 'milky')


def shiitake(request):
    return mushroom_detail(request, 'shiitake')


def mane(request):
    return mushroom_detail(request, 'mane')


def reishi(request):
    return mushroom_detail(request, 'reishi')


# =====================================================
# ORDER / CALLBACK REQUEST
# =====================================================

def order(request):
    if request.method == 'POST':
        form_type = request.POST.get('form_type', 'callback')

        # Existing quick callback form — keep its current behaviour.
        if form_type == 'callback':
            name = request.POST.get('name', '').strip()
            phone = request.POST.get('phone', '').strip()
            product = request.POST.get('product', '').strip()

            if name and phone and product:
                CallbackRequest.objects.create(
                    name=name,
                    phone=phone,
                    product=product,
                )
                messages.success(
                    request,
                    "Thank you! Our farm team will contact you shortly."
                )
            else:
                messages.error(request, "Please fill in all required fields.")

            return redirect(f"{reverse('core:order')}#order_request")

        # Product checkout form.
        customer_name = request.POST.get('customer_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        product_name = request.POST.get('product_name', '').strip()
        address = request.POST.get('address', '').strip()

        try:
            quantity = int(request.POST.get('quantity', '1'))
        except (TypeError, ValueError):
            quantity = 0

        if not all([customer_name, phone, product_name, address]) or quantity < 1:
            messages.error(request, "Please provide valid order details.")
            return redirect('core:order')

        new_order = ProductOrder.objects.create(
            customer_name=customer_name,
            phone=phone,
            product_name=product_name,
            quantity=quantity,
            address=address,
        )

        return redirect(
            'core:order_success',
            order_id=new_order.order_number,
        )

    return render(request, 'core/order.html')
def order_success(request, order_id):
    order = get_object_or_404(ProductOrder, order_number=order_id)
    return render(request, 'core/order_success.html', {'order': order})


# =====================================================
# CONTACT FORM
# =====================================================

def contact(request):

    success = False

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()
            success = True
            form = ContactForm()

        else:
            messages.error(
                request,
                "Please correct the errors below."
            )

    else:
        form = ContactForm()

    context = {
        'form': form,
        'success': success,
    }

    return render(
        request,
        'core/contact.html',
        context
    )



# =====================================================
# FRANCHISE APPLICATION
# =====================================================

def franchise(request):

    if request.method == 'POST':

        full_name = request.POST.get('fullName', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        city = request.POST.get('city', '').strip()

        preferred_location = request.POST.get(
            'preferredLocation', ''
        ).strip()

        investment_capacity = request.POST.get(
            'investmentCapacity', ''
        ).strip()

        timeframe = request.POST.get(
            'timeframe', ''
        ).strip()

        experience = request.POST.get(
            'experience', ''
        ).strip()

        comments = request.POST.get(
            'comments', ''
        ).strip()

        required_fields = [
            full_name,
            email,
            phone,
            city,
            investment_capacity,
            timeframe,
            experience,
        ]

        if not all(required_fields):
            messages.error(
                request,
                "Please fill out all required fields."
            )
            return redirect('core:franchise')

        try:

            FranchiseApplication.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                city=city,
                preferred_location=preferred_location,
                investment_capacity=investment_capacity,
                timeframe=timeframe,
                experience=experience,
                comments=comments,
            )

            return redirect('core:franchise_success')

        except Exception:
            messages.error(
                request,
                "Something went wrong while submitting your application. "
                "Please try again."
            )

            return redirect('core:franchise')

    return render(request, 'core/franchise.html')


# =====================================================
# FRANCHISE SUCCESS PAGE
# =====================================================

def franchise_success(request):

    return render(
        request,
        'core/franchise_success.html'
    )


# =====================================================
# JOB APPLICATION
# =====================================================

def apply_view(request):

    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name', ''
        ).strip()

        email = request.POST.get(
            'email', ''
        ).strip()

        phone = request.POST.get(
            'phone', ''
        ).strip()

        role = request.POST.get(
            'role', ''
        ).strip()

        resume = request.FILES.get('resume')

        cover_letter = request.POST.get(
            'cover_letter', ''
        ).strip()

        if full_name and email and role and resume:

            JobApplication.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                role=role,
                resume=resume,
                cover_letter=cover_letter,
            )

            messages.success(
                request,
                "Your application has been submitted successfully! "
                "We will get back to you soon.",
                extra_tags="job-application-success"
            )

        else:

            messages.error(
                request,
                "Please fill in all required fields."
            )

    return redirect(f"{reverse('core:about')}#careers")
