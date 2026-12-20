#include <stdio.h>
int main()
{
  /* printf("hello world \n"); */

    /* //increment operter
    // ++/ (pre increment)
   // /++ (post increment)
   int i=1;
   printf("%d \n", ++i); //increse, than use
   printf("%d \n", i);
   */
    /*
       //decrement operter
      // --/ (pre decrement)
     // /-- (post decrement)
     int i=4;
     printf("%d \n", i--); //than use,decrese
     printf("%d \n", i);
    */
    /*
     for (float i = 1.0; i <= 5.0; i++)
     {
       printf("%f \n", i);
     }
     for (char ch = 'a'; ch <= 't'; ch++)
     {
        printf("%c \n", ch);
     }*/
    /*
    int i = 1;
    while (i <= 5)
    {
     printf("hello world\n");
     i++;
    } */
    /*
        int n;
        printf("enter number:");
        scanf("%d",&n);

        int i=0;
        while(i<=n){
         printf("%d\n",i);
         i++;
        }
         */
    /*
        int n;
        printf("enter number:");
        scanf("%d", &n);
        for (int i = 0; i <= n; i++)
        {
        printf("%d\n", i);
        } */
    /*
        int i=1;
        do
        {
         printf("%d\n", i);
         i++;
        } while (i<=5);
      */
    /*
        int n;
        printf("Enter number: ");
        scanf("%d", &n);
        int sum = 0;
        for (int i = 1; i <= n; i++) {
            sum = sum + i;   // add i, not 1
        }
        printf("Sum is %d\n", sum);
        // Print numbers in reverse order
        for (int i = n; i >= 1; i--) {
            printf("%d\n", i);
        }
        */
    /* int n;
    printf("Enter number: ");
    scanf("%d", &n);
    int sum = 0;
    for (int i = 1, j = n; i <= n && j >= 1; i++, j--)
    {
        sum = sum + i;     // add i to sum
        printf("%d\n", j); // print j in reverse
    }
    printf("Sum is %d\n", sum); */
        /**int n;
        printf("Enter number: ");
        scanf("%d", &n);
    
        for (int i = 1; i <= 10; i++) {
            printf("%d\n", n*i);
        } */
    return 0;
}