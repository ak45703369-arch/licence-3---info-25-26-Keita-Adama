from django.db import migrations

def create_sample_data(apps, schema_editor):
    Service = apps.get_model('core', 'Service')
    TeamMember = apps.get_model('core', 'TeamMember')
    Testimonial = apps.get_model('core', 'Testimonial')

    Service.objects.create(name='Air Freight', description='Fast air delivery', icon_class='las la-plane', featured=True)
    Service.objects.create(name='Maritime Freight', description='Sea cargo services', icon_class='las la-ship', featured=True)
    Service.objects.create(name='Ground Freight', description='Road and truck logistics', icon_class='las la-truck', featured=True)

    TeamMember.objects.create(name='John', role='CEO', photo_path='assets/imgs/team/1.jpg')
    TeamMember.objects.create(name='Abigail', role='Director', photo_path='assets/imgs/team/2.jpg')
    TeamMember.objects.create(name='Anderson', role='Manager', photo_path='assets/imgs/team/3.jpg')
    TeamMember.objects.create(name='Donna', role='Analyst', photo_path='assets/imgs/team/4.jpg')
    TeamMember.objects.create(name='Bailey', role='Manager', photo_path='assets/imgs/team/5.jpg')

    Testimonial.objects.create(name='Alexandra Grant', designation='Los Angeles, USA', text='We are full-cycle software development and digital solutions company with rich expertise.', photo_path='assets/imgs/testimonials/1.jpg')
    Testimonial.objects.create(name='Alexandra Grant', designation='Los Angeles, USA', text='We are full-cycle software development and digital solutions company with rich expertise.', photo_path='assets/imgs/testimonials/2.jpg')
    Testimonial.objects.create(name='Alexandra Grant', designation='Los Angeles, USA', text='We are full-cycle software development and digital solutions company with rich expertise.', photo_path='assets/imgs/testimonials/3.jpg')

class Migration(migrations.Migration):
    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_data),
    ]

