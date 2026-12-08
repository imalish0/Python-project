# کلاس والد
class GeometricShape:

    def draw(self):
        pass


# کلاس مستطیل
class Rectangle(GeometricShape):

    def init(self, width, height):
        self.width = width
        self.height = height

    def draw(self):
        print("\nمستطیل:\n")
        for i in range(self.height):
            print("* " * self.width)


# کلاس مثلث
class Triangle(GeometricShape):

    def init(self, size):
        self.size = size

    def draw(self):
        print("\nمثلث:\n")
        for i in range(1, self.size + 1):
            print("* " * i)


# کلاس دایره
class Circle(GeometricShape):

    def init(self, radius):
        self.radius = radius

    def draw(self):
        print("\nدایره:\n")
        r = self.radius

        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x*x + y*y <= r*r:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()


# برنامه اصلی
while True:

    print("\n===== رسم اشکال هندسی =====")
    print("1. مستطیل")
    print("2. مثلث")
    print("3. دایره")
    print("4. خروج")

    choice = input("\nشکل موردنظر خود را انتخاب کنید: ")

    if choice == "1":
        width = int(input("عرض مستطیل را وارد کنید: "))
        height = int(input("ارتفاع مستطیل را وارد کنید: "))

        shape = Rectangle(width, height)
        shape.draw()

    elif choice == "2":
        size = int(input("اندازه مثلث را وارد کنید: "))

        shape = Triangle(size)
        shape.draw()

    elif choice == "3":
        radius = int(input("شعاع دایره را وارد کنید: "))

        shape = Circle(radius)
        shape.draw()

    elif choice == "4":
        print("برنامه با موفقیت پایان یافت.")
        break

    else:
        print("گزینه انتخابی نامعتبر است!")