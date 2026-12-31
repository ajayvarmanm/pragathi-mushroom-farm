# Register your models here.
from django.contrib import admin
from .models import Contact, FranchiseApplication, GalleryImage

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'uploaded_at')
    list_filter = ('category', 'is_active')
    search_fields = ('title',)




@admin.register(FranchiseApplication)
class FranchiseApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'city', 'investment_capacity', 'timeframe', 'submitted_at', 'is_processed')
    list_filter = ('is_processed', 'investment_capacity', 'timeframe', 'city', 'submitted_at')
    search_fields = ('full_name', 'email', 'phone', 'city', 'preferred_location')
    readonly_fields = ('submitted_at',)
    fieldsets = (
        ('Personal Information', {
            'fields': ('full_name', 'email', 'phone', 'city')
        }),
        ('Business Details', {
            'fields': ('preferred_location', 'investment_capacity', 'timeframe', 'experience')
        }),
        ('Additional Info', {
            'fields': ('comments',)
        }),
        ('Admin Notes', {
            'fields': ('is_processed', 'notes'),
            'classes': ('collapse',)
        }),
        ('Submission Info', {
            'fields': ('submitted_at',),
            'classes': ('collapse',)
        }),
    )
    actions = ['mark_as_processed', 'mark_as_pending']

    def mark_as_processed(self, request, queryset):
        queryset.update(is_processed=True)
        self.message_user(request, f"{queryset.count()} applications marked as processed.")
    mark_as_processed.short_description = "Mark selected as processed"

    def mark_as_pending(self, request, queryset):
        queryset.update(is_processed=False)
        self.message_user(request, f"{queryset.count()} applications marked as pending.")
    mark_as_pending.short_description = "Mark selected as pending"



    from django.contrib import admin
from .models import JobApplication

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'role', 'phone', 'submitted_at')
    list_filter = ('role', 'submitted_at')
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('submitted_at',)
    
    # Organize fields in the admin detail view
    fieldsets = (
        ('Applicant Details', {
            'fields': ('full_name', 'email', 'phone', 'role')
        }),
        ('Application Files & Notes', {
            'fields': ('resume', 'cover_letter', 'submitted_at')
        }),
    )

    from django.contrib import admin
from .models import CallbackRequest

@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    # Columns displayed in the main table list
    list_display = ('name', 'phone', 'product', 'is_resolved', 'created_at')
    
    # Allows the team to check off "is_resolved" directly from the list view without opening the item
    list_editable = ('is_resolved',)
    
    # Adds a right-hand sidebar filter to sort by pending vs. resolved calls
    list_filter = ('is_resolved', 'created_at')
    
    # Adds a search bar at the top to search by customer name, phone number, or product
    search_fields = ('name', 'phone', 'product')
    
    # Orders the list so the newest requests appear at the very top
    ordering = ('-created_at',)
    
    # Makes the submission timestamp read-only so it can't be accidentally edited
    readonly_fields = ('created_at',)