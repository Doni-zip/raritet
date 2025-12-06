from django.db import models

# Изадельство -> Книга (OneToMany)
# Автор -> Книга (OneToMany)
# Жанр <-> Книга (ManyToMany)
# Категория -> Книга (OneToMany)

# Издательство
class Publisher(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название издателя")
    founding_date = models.DateField(verbose_name="Дата основания")

    class Meta:
        verbose_name="Издатель"
        verbose_name_plural="Издатели"

    def __str__(self):
        return f"{self.name} ({self.founding_date})"
    
# Автор
class Author(models.Model):
    first_name = models.CharField(max_length=250, verbose_name="Имя")
    last_name = models.CharField(max_length=250, verbose_name="Фамилия")
    middle_name = models.CharField(max_length=250, null=True, blank=True, verbose_name="Второе имя")
    father_name = models.CharField(max_length=250, null=True, blank=True, verbose_name="Отчество")
    date_of_birth = models.DateField(verbose_name="Дата рождения")
    date_of_death = models.DateField(null=True, blank=True, verbose_name="Дата смерти")
    biographi = models.TextField(max_length=40000, verbose_name="Биография")

    def __str__(self):
        name = []
        names = [self.first_name, self.middle_name, self.last_name, self.father_name]

        for n in names:
            if n:
                name.append(n)

        result = f"{" ".join(name)} ({self.date_of_birth})"

        if self.date_of_death:
            result += f" - ({self.date_of_death})"

        return result
    
    class Meta:
        verbose_name="Автор"
        verbose_name_plural="Авторы"

# Жанр
class Genre(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название жанра")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name="Жанр"
        verbose_name_plural="Жанры"

# Категория
class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название категории")

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name="Категория"
        verbose_name_plural="Категории"

class Book(models.Model):
    COVER_TYPES = (
        ('soft', 'Мягкая обложка'),
        ('hard', 'Твердая обложка')
    )
    
    name = models.CharField(max_length=255, verbose_name="Название книги")
    price = models.PositiveIntegerField(verbose_name="Стоимость")
    discription = models.TextField(max_length=2000, verbose_name="Короткое содержание")
    cover_type = models.CharField(choices=COVER_TYPES, max_length=16, verbose_name="Тип обложки")
    release_date = models.DateField(verbose_name="Дата релиза")
    page_count = models.PositiveIntegerField(verbose_name="Количество страниц")

    class Meta:
        verbose_name="Книга"
        verbose_name_plural="Книги"

    # relations
    author = models.ForeignKey(Author, on_delete=models.CASCADE, verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, verbose_name="Издатель")
    genre = models.ManyToManyField(Genre, verbose_name="Жанр")

    def __str__(self):
        return f"{self.name} ({self.release_date})"
    