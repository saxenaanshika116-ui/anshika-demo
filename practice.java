import java.util.*; 
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                // TODO: Tokenize the line. Join tokens with ", "
                String result = ","; 
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
}

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                List<String> tokens = new ArrayList<>();
                for (char c : line.toCharArray()) {
                    if (!Character.isWhitespace(c)) {
                        tokens.add(String.valueOf(c));
                    }
                }
                String result = String.join(", ", tokens);
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
}

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                // Logic here
                String result = "";
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
}  

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                String[] tokens = line.trim().split("\\s+");
                int resultValue = Integer.parseInt(tokens[0]);
                for (int i = 1; i < tokens.length; i += 2) {
                    String op = tokens[i];
                    int num = Integer.parseInt(tokens[i + 1]);
                    if (op.equals("+")) {
                        resultValue += num;
                    } else if (op.equals("-")) {
                        resultValue -= num;
                    }
                }
                String result = String.valueOf(resultValue);
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
}

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                // Logic for MDAS
                String result = "";
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
} 

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();

            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                String[] tokens = line.trim().split("\\s+");
                List<String> list = new ArrayList<>(Arrays.asList(tokens));
                // First handle * and /
                for (int i = 0; i < list.size(); i++) {
                    String token = list.get(i);
                    if (token.equals("*") || token.equals("/")) {
                        int left = Integer.parseInt(list.get(i - 1));
                        int right = Integer.parseInt(list.get(i + 1));
                        int value = token.equals("*") ? left * right : left / right;
                        list.set(i - 1, String.valueOf(value));
                        list.remove(i);     
                        list.remove(i);     
                        i--;
                    }
                }
                // Then handle + and -
                int resultValue = Integer.parseInt(list.get(0));
                for (int i = 1; i < list.size(); i += 2) {
                    String op = list.get(i);
                    int num = Integer.parseInt(list.get(i + 1));
                    if (op.equals("+")) resultValue += num;
                    else if (op.equals("-")) resultValue -= num;
                }
                String result = String.valueOf(resultValue);
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
} 

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                // Logic for PEMDAS
                String result = "";
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
}  

import java.util.*;
public class Solution {
    static int prec(char c){
        if(c=='+'||c=='-') return 1;
        if(c=='*'||c=='/') return 2;
        return 0;
    }
    static int apply(int a,int b,char op){
        if(op=='+') return a+b;
        if(op=='-') return a-b;
        if(op=='*') return a*b;
        return a/b;
    }
    public static void main(String[] args){
        Scanner sc=new Scanner(System.in);
        String line=sc.nextLine();
        Stack<Integer> val=new Stack<>();
        Stack<Character> op=new Stack<>();
        for(int i=0;i<line.length();i++){
            char c=line.charAt(i);
            if(c==' ') continue;
            if(Character.isDigit(c)){
                int num=0;
                while(i<line.length() && Character.isDigit(line.charAt(i)))
                    num=num*10+(line.charAt(i++)-'0');
                val.push(num); i--;
            }
            else if(c=='(') op.push(c);
            else if(c==')'){
                while(op.peek()!='(')
                    val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
                op.pop();
            }
            else{
                while(!op.isEmpty() && prec(op.peek())>=prec(c))
                    val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
                op.push(c);
            }
        }

        while(!op.isEmpty())
            val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
        System.out.println("[{\"key\":[\""+val.pop()+"\"]}]");
    }
}

import java.util.*;
public class Solution {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        List<String> results = new ArrayList<>();
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine();
            if (line.trim().isEmpty()) {
                results.add("{\"key\":[]}");
            } else {
                // Final logic with error handling
                String result = "";
                String escaped = result.replace("\\", "\\\\").replace("\"", "\\\"");
                results.add("{\"key\":[\"" + escaped + "\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for (int i = 0; i < results.size(); i++) {
            System.out.print(results.get(i));
            if (i < results.size() - 1) System.out.print(",");
        }
        System.out.println("]");
    }
} 
          
import java.util.*;
public class Solution {
    static int prec(char c){
        if(c=='+'||c=='-') return 1;
        if(c=='*'||c=='/') return 2;
        return 0;
    }
    static int apply(int a,int b,char op){
        if(op=='+') return a+b;
        if(op=='-') return a-b;
        if(op=='*') return a*b;
        return a/b;
    }
    static String evaluate(String line){
        try{
            Stack<Integer> val=new Stack<>();
            Stack<Character> op=new Stack<>();
            for(int i=0;i<line.length();i++){
                char c=line.charAt(i);
                if(c==' ') continue;
                if(Character.isDigit(c)){
                    int num=0;
                    while(i<line.length() && Character.isDigit(line.charAt(i)))
                        num=num*10+(line.charAt(i++)-'0');
                    val.push(num); i--;
                }
                else if(c=='(') op.push(c);
                else if(c==')'){
                    while(op.peek()!='(')
                        val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
                    op.pop();
                }
                else{
                    while(!op.isEmpty() && prec(op.peek())>=prec(c))
                        val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
                    op.push(c);
                }
            }
            while(!op.isEmpty())
                val.push(apply(val.remove(val.size()-2),val.pop(),op.pop()));
            return String.valueOf(val.pop());
        }
        catch(Exception e){
            return "Invalid Expression";
        }
    }
    public static void main(String[] args){
        Scanner scanner=new Scanner(System.in);
        List<String> results=new ArrayList<>();
        while(scanner.hasNextLine()){
            String line=scanner.nextLine();
            if(line.trim().isEmpty()){
                results.add("{\"key\":[]}");
            }
            else{
                String result=evaluate(line);
                String escaped=result.replace("\\","\\\\").replace("\"","\\\"");
                results.add("{\"key\":[\""+escaped+"\"]}");
            }
        }
        scanner.close();
        System.out.print("[");
        for(int i=0;i<results.size();i++){
            System.out.print(results.get(i));
            if(i<results.size()-1) System.out.print(",");
        }
        System.out.println("]");
    }
}
