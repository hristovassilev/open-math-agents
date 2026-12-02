// Directly count the certificate's (4,4)-curve over F_(71²), independently of Cartier data.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
constexpr int p = 71, q = p*p;
constexpr int biform[5][5] = {{56,31,10,23,70},{17,19,20,32,10},{24,62,33,59,34},{16,2,22,56,12},{29,21,59,41,3}};
// F_71[i], i²=-1, since 71=3 mod 4.
int multiply(int u,int v) { int a=u%p,b=u/p,c=v%p,d=v/p; return (p*p+a*c-b*d)%p + p*((a*d+b*c)%p); }
int plusF(int u,int v) { return ((u%p+v%p)%p)+p*((u/p+v/p)%p); }
int main() {
    std::vector<unsigned short> mult(q*q), plus(q*q);
    for(int i=0;i<q;i++) for(int j=0;j<q;j++) { mult[i*q+j]=multiply(i,j); plus[i*q+j]=plusF(i,j); }
    int count=0;
    for(int t=0;t<=q;t++) {
        std::array<int,5> co{};
        for(int j=0;j<5;j++) {
            co[j]=biform[4][j];
            if(t<q) for(int i=3;i>=0;i--) co[j]=plus[mult[co[j]*q+t]*q+biform[i][j]];
        }
        for(int v=0;v<=q;v++) {
            int w=co[4];
            if(v<q) for(int j=3;j>=0;j--) w=plus[mult[w*q+v]*q+co[j]];
            if(w==0) count++;
        }
    }
    std::cout << "F71 squared points " << count << "\n";
    // The Hasse-Witt charpoly gives trace := 7² - 2·6 = 37 modulo 71.
    assert(((q+1-count-37)%p)==0);
}
