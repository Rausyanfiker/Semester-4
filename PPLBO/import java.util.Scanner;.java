
import java.util.Scanner;
public class kali
{
    public static void main(String[]args)
    {
        Scanner input = new Scanner(System.in);
        System.out.println("Masukkan angka yang ingin dikalikan : ");
        int size = input.nextInt();
        int x=1;
        int y=1;
        System.out.println("--------------------------------------------------------------------------"); //Ganti baris
        System.out.print("Kali");
        for(;x<size+1;)
        {
            for(;x<=size;)
            {
            System.out.print("| "+x+"");
            x++; //X ditambahkan kekanan
            }
            System.out.println();
            System.out.println("--------------------------------------------------------------------------"); //Ganti baris
            
            for(;y<=size;)
            {
            System.out.print("| "+y+" ");
            x=1; //X pada baris kedua = 1
                for(;x<=size;)
                {
                System.out.print("| "+x*y+""); //Perkalian kanan dan kiri
                x++; //X baris kedua ditambah
                }    
            y++; //Y ditambahkan kebawah
            System.out.println();
            System.out.println("---------------------------------------------------------------------------"); //Ganti baris
            }
        }
    }
}