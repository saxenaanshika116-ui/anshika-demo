/* using System;
class Program
{
    static void Main()
    {
        Console.WriteLine("Aapka naam kya hai?");
        string name = Console.ReadLine();
        Console.WriteLine("Hello " + name + ", C# seekhne mein maza aa raha hai?");
    }
} */  
/* using System;
namespace DotNetConcept
{
    // This is my first C# program.
    class Program
    {
        static void Main(string[] args)
        {
            System.Console.WriteLine("My name is Anshika Saxena.");
            System.Console.WriteLine("I am a student of the BCA Department.");
            System.Console.WriteLine("I am a student of Invertis University, Bareilly.");
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int Num1, Num2, result;
            int option;
            Console.Write("Enter the First Number : ");
            Num1 = Convert.ToInt32(Console.ReadLine());
            Console.Write("Enter the Second Number : ");
            Num2 = Convert.ToInt32(Console.ReadLine());
            Console.WriteLine("\nMain Menu");
            Console.WriteLine("1. Addition");
            Console.WriteLine("2. Subtraction");
            Console.WriteLine("3. Multiplication");
            Console.WriteLine("4. Division");
            Console.Write("Enter the Operation you want to perform (1-4): ");
            option = Convert.ToInt32(Console.ReadLine());
            switch (option)
            {
                case 1:
                    result = Num1 + Num2;
                    Console.WriteLine("The result of Addition is : {0}", result);
                    break;

                case 2:
                    result = Num1 - Num2;
                    Console.WriteLine("The result of Subtraction is : {0}", result);
                    break;

                case 3:
                    result = Num1 * Num2;
                    Console.WriteLine("The result of Multiplication is : {0}", result);
                    break;

                case 4:
                    if (Num2 != 0)
                    {
                        result = Num1 / Num2;
                        Console.WriteLine("The result of Division is : {0}", result);
                    }
                    else
                    {
                        Console.WriteLine("Error: Division by zero is not allowed.");
                    }
                    break;

                default:
                    Console.WriteLine("Invalid Option");
                    break;
            }

            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            float a = 15.0F, b = 20.75F, c = 15.0F;
            Console.WriteLine("a=" + a);
            Console.WriteLine("b=" + b);
            Console.WriteLine("c=" + c);
            Console.WriteLine("a<b is" + (a < b));
            Console.WriteLine("a>b is" + (a > b));
            Console.WriteLine("a==c is" + (a == c));
            Console.WriteLine("a<=c is" + (a <= c));
            Console.WriteLine("a>=b is" + (a >= b));
            Console.WriteLine("b!=c is" + (b != c));
            Console.WriteLine("b==a+c is" + (b == a + c));
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            bool a = true;
            bool b = false;
            Console.WriteLine("a && b = " + (a && b));
            Console.WriteLine("a | b = " + (a | b));
            Console.WriteLine("!(a && b) = " + !(a && b));
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int a = 1;
            int b = 2;
            int c;
            int d;
            c = ++b;
            d = a++;
            c++;
            Console.WriteLine("a = " + a);
            Console.WriteLine("b = " + b);
            Console.WriteLine("c = " + c);
            Console.WriteLine("d = " + d);
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            Double number = -5.5;
            String result;
            result = (number > 0.0) ? "positive" : "not positive";
            Console.WriteLine(number + " is " + result);
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int a = 60; //60= 0011 1100 
            int b = 13; //13= 0000 1101 
            int c = 0;
            c = a & b; //12=00001100 
            Console.WriteLine("a & b = " + c);
            c = a | b;
            //61 = 0011 1101 
            Console.WriteLine("a | b = " + c);
            c = a ^ b;
            // 49 = 0011 0001 
            Console.WriteLine("a ^ b = " + c);
            c = ~a;
            //-61 = 1100 0011 
            Console.WriteLine("~a = " + c);
            c = a << 2; //240=11110000
            Console.WriteLine("a << 2 = " + c);
            c = a >> 2; //15=1111
            Console.WriteLine("a >> 2 = " + c);
            Console.ReadLine();
        }
    }
}  */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int x, y, z;
            Console.WriteLine("Enter three integers ");
            x = Convert.ToInt32(Console.ReadLine());
            y = Convert.ToInt32(Console.ReadLine());
            z = Convert.ToInt32(Console.ReadLine());
            if (x > y && x > z)
                Console.WriteLine("First number is largest.");
            else if (y > x && y > z)
                Console.WriteLine("Second number is largest.");
            else if (z > x && z > y)
                Console.WriteLine("Third number is largest.");
            else
                Console.WriteLine("Entered numbers are not distinct.");
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int n1 = 0, n2 = 1, n3, i, count = 10;
            Console.WriteLine(" Fibonacci Series- ");
            Console.WriteLine(" " + n1);//printing 0
            Console.WriteLine(" " + n2);//printing 1
            for (i = 2; i < count; ++i)//loop starts from 2 because 0 and 1 are already printed
            {
                n3 = n1 + n2;
                Console.WriteLine(" " + n3);
                n1 = n2;
                n2 = n3;
            }
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int r, sum = 0, temp;
            int n = 454;//It is the number variable to be checked for palindrome
            temp = n;
            while (n > 0)
            {
                r = n % 10; //getting remainder
                sum = (sum * 10) + r;
                n = n / 10;
            }
            if (temp == sum)
                Console.WriteLine("palindrome number ");
            else
                Console.WriteLine("not palindrome");
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int c = 0, a, temp;
            int n = 0;//It is the number to check armstrong
            Console.WriteLine("Enter the Number : ");
            n = Convert.ToInt32(Console.ReadLine());
            temp = n;
            do
            {
                a = n % 10;
                n = n / 10;
                c = c + (a * a * a);
            } while (n > 0);
            if (temp == c)
                Console.WriteLine("armstrong number");
            else
                Console.WriteLine("Not armstrong number");
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args) 
        {
            int i, m = 0, flag = 0;
            int n = 17;//it is the number to be checked
            m = n / 2;
            for (i = 2; i <= m; i++)
            {
                if (n % i == 0)
                {
                    Console.WriteLine("Number is not prime");
                    flag = 1;
                    break;
                }
            }
            if (flag == 0)
                Console.WriteLine("Number is prime");
            Console.ReadLine();
        }
    }
} */
/* namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int[] numbers = { 10, 20, 30, 40, 50 };
            foreach (int x in numbers)
            {
                if (x == 30)
                {
                    continue;
                }
                Console.WriteLine(x);
                Console.WriteLine("\n");
            }
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            Factorial f = new Factorial();
            Console.WriteLine(f.fact(5));
            Console.ReadLine();
        }
    }
    class Factorial
    {
        // this is a recusive function
        public int fact(int n)
        {
            int result;
            if (n == 1) return 1;
            result = fact(n - 1) * n;
            return result;
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int a = 115;
            Console.WriteLine(a);
            // Implicit conversion from a to b.
            double b = a;
            Console.WriteLine(b);
            // Implicit conversion from a to b.
            int c = (int)b;
            Console.WriteLine(c);
            //boxing
            object obj = a;
            Console.WriteLine("\nThe value-type value = {0}", a);
            Console.WriteLine("\nThe object-type value = {0}", obj);
            a = 456;
            // Change the contents of i
            Console.WriteLine("\nThe value-type value = {0}", a);
            Console.WriteLine("\nThe object-type value = {0}", obj);
            int j = (int)obj;
            Console.WriteLine("\nThe value-type value = {0}", a);
            Console.WriteLine("\nThe value-type value = {0}", j);
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine(Adder.add(11, 11));
            Console.WriteLine(Adder.add(11, 11, 11));
            Console.ReadLine();
        }
    }
    class Adder
    {
        public static int add(int a, int b)
        {
            return a + b;
        }
        public static int add(int a, int b, int c)
        {
            return a + b + c;
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            BC b;   // Declare reference of base class--
            b = new BC();   // Base class object
            b.Display();
            b = new DC();   // Derived class object
            b.Display();
            Console.ReadLine();
        }
    }
    class BC
    {
        public virtual void Display()
        {
            Console.WriteLine("BC::Display");
        }
    }
    class DC : BC
    {
        public override void Display()
        {
            Console.WriteLine("DC::Display");
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            double l, b, h, r, s;
            findArea area = new findArea();
            Console.WriteLine("\nEnter Base & Vertical Height of Triangle: ");
            b = Convert.ToDouble(Console.ReadLine());
            h = Convert.ToDouble(Console.ReadLine());
            area.findTriangle(b, h);
            Console.WriteLine("\nEnter Length & Breadth of Rectangle: ");
            l = Convert.ToDouble(Console.ReadLine());
            b = Convert.ToDouble(Console.ReadLine());
            area.findRectangle(l, b);
            Console.WriteLine("\nEnter Side of a Square: ");
            s = Convert.ToDouble(Console.ReadLine());
            area.findSquare(s);
            Console.WriteLine("\nEnter Radius of Circle: ");
            r = Convert.ToDouble(Console.ReadLine());
            area.findCircle(r);
            Console.ReadLine();
        }
    }
    public abstract class calcArea
    {
        public abstract void findTriangle(double b, double h);
        public abstract void findRectangle(double l, double b);
        public abstract void findSquare(double s);
        public abstract void findCircle(double r);
    }
    public class findArea : calcArea
    {
        public override void findTriangle(double b, double h)
        {
            double area = (b * h) / 2;
            Console.WriteLine("Area of Triangle: " + area);
        }
        public override void findRectangle(double l, double b)
        {
            double area = l * b;
            Console.WriteLine("Area of Rectangle: " + area);
        }
        public override void findSquare(double s)
        {
            double area = s * s;
            Console.WriteLine("Area of Square: " + area);
        }
        public override void findCircle(double r)
        {
            double area = 3.14 * r * r;
            Console.WriteLine("Area of Circle: " + area);
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            string strOriginal = "These functions will come handy";
            string strModified = String.Empty;
            // Split a String
            char[] delim = { ' ' };
            string[] strArr = strOriginal.Split(delim);
            Console.WriteLine("Splitting the string:");
            foreach (string s in strArr)
            {
                Console.WriteLine(s);
            }
            // Extract SubStrings from a String
            Console.WriteLine("\nSubstring examples:");
            // only starting position specified
            strModified = strOriginal.Substring(25);
            Console.WriteLine(strModified);
            // starting position and length specified
            strModified = strOriginal.Substring(20, 3);
            Console.WriteLine(strModified);
            // Compare Two Strings
            Console.WriteLine("\nString comparison:");
            int result = string.Compare(strOriginal, strModified, false);
            if (result < 0)
                Console.WriteLine("strOriginal is less than strModified");
            else if (result > 0)
                Console.WriteLine("strOriginal is more than strModified");
            else
                Console.WriteLine("Both strings are equal");
            // Test if String is null or Zero Length
            Console.WriteLine("\nNull or empty check:");
            bool check = String.IsNullOrEmpty(strOriginal);
            if (check)
                Console.WriteLine("String is null or Zero Length.");
            else
                Console.WriteLine("String is not null or Zero Length");
            // Convert the Case of a String
            Console.WriteLine("\nCase conversion:");
            Console.WriteLine(strOriginal.ToLower());
            Console.WriteLine(strOriginal.ToUpper());
            Console.ReadKey();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    interface IOne
    {
        void ONE(); //Pure Abstract Method Signature
    }
    interface ITwo
    {
        void TWO();
    }
    interface IThree : IOne
    {
        void THREE();
    }
    interface IFour
    {
        void FOUR();
    }
    interface IFive : IThree
    {
        void FIVE();
    }
    interface IEVEN : ITwo, IFour { }
    class ODDEVEN : IEVEN, IFive //Must Implement all the abstract method, in Derived class.
    {
        public void ONE() //Implementation of Abstract Method.
        {
            Console.WriteLine("This is ONE");
        }
        public void TWO()
        {
            Console.WriteLine("This is TWO");
        }
        public void THREE()
        {
            Console.WriteLine("This is THERE");
        }
        public void FOUR()
        {
            Console.WriteLine("This is FOUR");
        }
        public void FIVE()
        {
            Console.WriteLine("This is FIVE");
        }
    }
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("This is ODD");
            IFive obj1 = new ODDEVEN();
            obj1.ONE();
            obj1.THREE();
            obj1.FIVE();
            Console.WriteLine("\n\nThis is EVEN");
            IEVEN obj2 = new ODDEVEN();
            obj2.TWO();
            obj2.FOUR();
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            int x = 0;
            int div = 0;
            try
            {
                div = 100 / x;
                Console.WriteLine("Not executed line");
            }
            catch (DivideByZeroException )
            {
                Console.WriteLine("Exception occured");
            }
            finally
            {
                Console.WriteLine("Finally Block");
            }
            Console.WriteLine("Result is {0}", div);
            Console.ReadLine();
        }
    }
} */
/* using System;
using System.Threading;
namespace DotNetConcept
{
    class Program
    {
        public static void ThreadMethod()
        {
            for (int i = 0; i < 10; i++)
            {
                Console.WriteLine("ThreadCount: {0}", i);
                Thread.Sleep(0);
            }
        }
        static void Main(string[] args)
        {
            Thread t = new Thread(new ThreadStart(ThreadMethod));
            t.Start();
            for (int i = 0; i < 5; i++)
            {
                Console.WriteLine("Main thread is doing its work");
                Thread.Sleep(0);
            }
            t.Join();
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    // Define delegate type
    delegate int NumberChanger(int n);
    class Program
    {
        // Shared variable
        static int num = 10;
        // Methods to be used with delegate
        public static int AddNum(int p)
        {
            num += p;
            return num;
        }
        public static int MultNum(int q)
        {
            num *= q;
            return num;
        }
        public static int GetNum()
        {
            return num;
        }
        static void Main(string[] args)
        {
            // Create delegate instances
            NumberChanger nc1 = new NumberChanger(AddNum);
            NumberChanger nc2 = new NumberChanger(MultNum);
            // Call methods using delegates
            nc1(25);
            Console.WriteLine("Value of Num: {0}", GetNum());
            nc2(5);
            Console.WriteLine("Value of Num: {0}", GetNum());
            Console.ReadLine();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            Distance d1 = new Distance();
            Distance d2 = new Distance();
            d1.Values = 10;
            d2.Values = 20;
            Distance d3 = d1 + d2;
            Console.WriteLine("Sun is {0}" + d3.Values);
            Console.Read();
        }
    }
    class Distance
    {
        public int Values
        {
            get;
            set;
        }
        public static Distance operator +(Distance d1, Distance d2)
        {
            Distance d = new Distance();
            d.Values = d1.Values + d2.Values;
            return d;
        }
    }
} */
/* using System;
using System.IO;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            BinaryWriter bw;
            BinaryReader br;
            int i = 13;
            double d = 2.56317;
            bool b = true;
            string s = "Hello World !!";
            //create the file
            try
            {
            }
bw = newBinaryWriter(new FileStream("mydata", FileMode.Create));
catch (IOException e)
        {
                Console.WriteLine(e.Message + "\n Cannot create file.");
                return;
            }
            //writing into the file
            try
            {
            }
bw.Write(i);
            bw.Write(d);
            bw.Write(b);
            bw.Write(s);
catch (IOException e)
        {
                Console.WriteLine(e.Message + "\n Cannot write to file.");
                return;
            }
            bw.Close();
            //reading from the file
            try
            {
            }
br = new BinaryReader(new FileStream("mydata", FileMode.Open));
catch (IOException e)
        {
                Console.WriteLine(e.Message + "\n Cannot open file.");
                return;
            }
            try
            {
                i = br.ReadInt32();
                Console.WriteLine("Integer data: {0}", i);
                d = br.ReadDouble();
                Console.WriteLine("Double data: {0}", d);
                b = br.ReadBoolean();
                Console.WriteLine("Boolean data: {0}", b);
                s = br.ReadString();
                Console.WriteLine("String data: {0}", s);
            }
            catch (IOException e)
            {
                Console.WriteLine(e.Message + "\n Cannot read from file.");
                return;
            }
            //close the file
            br.Close();
            Console.ReadKey();
        }
    }
} */
/* using System;
using System.IO;
namespace DotNetConcept
{
    class Program
    {
        static void Main(string[] args)
        {
            BinaryWriter bw;
            BinaryReader br;
            int i = 13;
            double d = 2.56317;
            bool b = true;
            string s = "Hello World !!";
            // Create the file and write data
            try
            {
                bw = new BinaryWriter(new FileStream("mydata.dat", FileMode.Create));
                bw.Write(i);
                bw.Write(d);
                bw.Write(b);
                bw.Write(s);
                bw.Close();
            }
            catch (IOException e)
            {
                Console.WriteLine(e.Message + "\n Cannot create or write to file.");
                return;
            }
            // Read data back from the file
            try
            {
                br = new BinaryReader(new FileStream("mydata.dat", FileMode.Open));
                i = br.ReadInt32();
                Console.WriteLine("Integer data: {0}", i);
                d = br.ReadDouble();
                Console.WriteLine("Double data: {0}", d);
                b = br.ReadBoolean();
                Console.WriteLine("Boolean data: {0}", b);
                s = br.ReadString();
                Console.WriteLine("String data: {0}", s);
                br.Close();
            }
            catch (IOException e)
            {
                Console.WriteLine(e.Message + "\n Cannot read from file.");
                return;
            }
            Console.ReadKey();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    struct MyStruct
    {
        public int x;
        public int y;
        public enum Days
        {
            Monday = 1, Tuesday, Wednesday, Thursday, Friday, Saturday,
            Sunday
        };
        public void getdaynumber()
        {
            Console.WriteLine("Thursday is the " + (int)(Days.Thursday) + " of the week.");
        }
    }
    class Program
    {
        static void Main(string[] args)
        {
            MyStruct ms = new MyStruct();
            ms.x = 10;
            ms.y = 20;
            int sum = ms.x + ms.y;
            Console.WriteLine("The sum is {0}.", sum);
            ms.getdaynumber();
            Console.ReadKey();
        }
    }
} */
/* using System;
namespace DotNetConcept
{
    class Program
    {
        void printpascaltriangle(int rows)
        {
            System.Console.WriteLine("Pascal Triangle- ");
            int n = rows;
            for (int y = 0; y < n; y++)
            {
                int c = 1;
                for (int q = 0; q < n - y; q++)
                {
                    System.Console.Write(" ");
                }
                for (int x = 0; x <= y; x++)
                {
                    System.Console.Write(" {0:D} ", c);
                    c = c * (y - x) / (x + 1);
                }
                System.Console.WriteLine();
                System.Console.WriteLine();
            }
        }
        void printFloydsTriangle(int rows)
        {
            System.Console.WriteLine("Floyds Triangle- ");
            int i, j, k = 1;
            for (i = 1; i <= rows; i++)
            {
                for (j = 1; j < i + 1; j++)
                {
                    Console.Write(k++ + " ");
                }
                Console.Write("\n");
            }
        }
        static void Main(string[] args)
        {
            System.Console.Write("Enter the number of rows for Pascal Triangle and Floyd's Triangle:");
            int numofrows = Convert.ToInt32(System.Console.ReadLine());
            Program p = new Program();
            p.printFloydsTriangle(numofrows);
            p.printpascaltriangle(numofrows);
            System.Console.WriteLine();
            Console.ReadKey();
        }
    }
}  */