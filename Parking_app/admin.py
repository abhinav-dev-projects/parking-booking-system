from django.contrib import admin
from .models import ParkingLot, ParkingSpace, Booking, Profile, AdminSettings

class ParkingSpaceInline(admin.TabularInline):
    model = ParkingSpace
    extra = 1

class ParkingLotAdmin(admin.ModelAdmin):
    inlines = [ParkingSpaceInline]
    list_display = ('name', 'address', 'total_spaces', 'available_spaces', 'hourly_rate')
    search_fields = ('name', 'address')
    list_filter = ('is_24_7', 'has_security', 'is_covered', 'has_ev_charging')

class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'space', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'is_paid')
    search_fields = ('user__username', 'space__space_number')

admin.site.register(ParkingLot, ParkingLotAdmin)
admin.site.register(ParkingSpace)
admin.site.register(Booking, BookingAdmin)
admin.site.register(Profile)
admin.site.register(AdminSettings)


from django.contrib import admin
from .models import FAQCategory, FAQItem, SupportMessage, SupportResponse

class FAQItemInline(admin.TabularInline):
    model = FAQItem
    extra = 1

@admin.register(FAQCategory)
class FAQCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    inlines = [FAQItemInline]

@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order')
    list_filter = ('category',)
    search_fields = ('question', 'answer')

class SupportResponseInline(admin.TabularInline):
    model = SupportResponse
    extra = 0
    readonly_fields = ('created_at', 'updated_at')
    fields = ('admin', 'message_text', 'created_at', 'updated_at')

@admin.register(SupportMessage)
class SupportMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('subject', 'message', 'user__username', 'user__email')
    inlines = [SupportResponseInline]
    readonly_fields = ('created_at', 'updated_at')

@admin.register(SupportResponse)
class SupportResponseAdmin(admin.ModelAdmin):
    list_display = ('id', 'message', 'admin', 'created_at')
    list_filter = ('created_at', 'admin')
    search_fields = ('message_text', 'message__subject', 'admin__username')
    readonly_fields = ('created_at', 'updated_at')