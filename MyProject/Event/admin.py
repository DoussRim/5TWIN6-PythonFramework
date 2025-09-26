from django.contrib import admin,messages
from .models import Event,participation_event
from datetime import datetime
# Register your models here.*
class Participation(admin.StackedInline):
# class Participation(admin.TabularInline)
    model=participation_event
    extar=2
    readonly_fields=('participation_date',)
    classes=['collapse']
class FilterEvent(admin.SimpleListFilter):
    title="Evenet Date"
    parameter_name='evt_date'
    def lookups(self, request, model_admin):
        return (
                ('PE',('Past Events')),
                ('UE',('Upcoming Events')),
                ('TE',('Today Events'))
                )
    def queryset(self, request, queryset):
        if self.value()=='PE':
            return queryset.filter(evt_date__lt=datetime.today())
        if self.value()=='UE':
            return queryset.filter(evt_date__gt=datetime.today())
        if self.value()=='TE':
            return queryset.filter(evt_date__exact=datetime.today())
        
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display=('title','description','state','evt_date','organizer')
    list_per_page=1
    search_fields=('title','evt_date')
    ordering=['-evt_date']
    def accept_state(self,request,queryset):
        req=queryset.update(state=True)
        if req==1:
            msg="1 event was"
        else: 
            msg=f"{req} events were"
        messages.success(request,f"{msg} successfully updated")
    accept_state.short_description="State True"
    def refuse_state(self,request,queryset):
        req=queryset.update(state=False)
        if req==1:
            msg="1 event was"
        else: 
            msg=f"{req} events were"
        messages.success(request,f"{msg} successfully updated")
    
    refuse_state.short_description="State False"
    actions=[accept_state,refuse_state]
    list_filter=['title','organizer',FilterEvent]
    readonly_fields=['creation_date','updated_date']
    fieldsets=(
        ('A propos',
         {'fields':('title','description','image','nbe_participant')}),
        ('Event Dates',{
            'fields':('evt_date','creation_date','updated_date')
        }),
        (None,{
            'fields':('organizer',)
        }),
    )
    autocomplete_fields=['organizer']
    inlines=[Participation]
@admin.register(participation_event)
class AdminParticipation(admin.ModelAdmin):
    pass
# admin.site.register(Event,EventAdmin)