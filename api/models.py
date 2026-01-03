from django.db import models
from django.core.exceptions import ValidationError


class SpyCat(models.Model):
    name = models.CharField(max_length=100)
    years_of_experience = models.IntegerField()
    breed = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'spy_cats'


class Mission(models.Model):
    cat = models.ForeignKey(
        SpyCat,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='missions'
    )
    complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Mission {self.id}"

    def clean(self):
        # Check if all targets are complete
        if self.pk:  # Only for existing missions
            all_targets_complete = all(
                target.complete for target in self.targets.all()
            )
            if not all_targets_complete and self.complete:
                raise ValidationError("Cannot mark mission as complete until all targets are complete")

    class Meta:
        db_table = 'missions'


class Target(models.Model):
    mission = models.ForeignKey(
        Mission,
        on_delete=models.CASCADE,
        related_name='targets'
    )
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    notes = models.TextField(blank=True, default='')
    complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.mission}"

    class Meta:
        db_table = 'targets'