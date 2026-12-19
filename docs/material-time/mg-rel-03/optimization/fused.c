#include <stdint.h>
#include <math.h>
/* FP64 CSR Lanczos, explicit zero projection and reusable state. */
void advance(int n, int *ptr, int *ind, double *val, double *u,
             double *q, double *old, double *v, double *alpha, double *beta,
             int begin, int end) {
    double last=begin ? beta[begin-1] : 0.;
    for(int j=begin;j<end;j++){
        double a=0.;
        for(int i=0;i<n;i++){
            double s=0.;
            for(int k=ptr[i];k<ptr[i+1];k++)s += val[k]*q[ind[k]];
            v[i]=s-last*old[i];
        }
        // Separate reductions preserve the original recurrence operations.
        double a0=0.,a1=0.,a2=0.,a3=0.;
        int i=0;
        for(;i+3<n;i+=4){a0+=q[i]*v[i];a1+=q[i+1]*v[i+1];a2+=q[i+2]*v[i+2];a3+=q[i+3]*v[i+3];}
        a=(a0+a1)+(a2+a3);
        for(;i<n;i++)a+=q[i]*v[i];
        alpha[j]=a;
        for(i=0;i<n;i++)v[i]-=a*q[i];
        double d0=0.,d1=0.,d2=0.,d3=0.;
        for(i=0;i+3<n;i+=4){d0+=u[i]*v[i];d1+=u[i+1]*v[i+1];d2+=u[i+2]*v[i+2];d3+=u[i+3]*v[i+3];}
        double d=(d0+d1)+(d2+d3);
        for(;i<n;i++)d+=u[i]*v[i];
        for(i=0;i<n;i++)v[i]-=u[i]*d;
        double b0=0.,b1=0.,b2=0.,b3=0.;
        for(i=0;i+3<n;i+=4){b0+=v[i]*v[i];b1+=v[i+1]*v[i+1];b2+=v[i+2]*v[i+2];b3+=v[i+3]*v[i+3];}
        double b=(b0+b1)+(b2+b3);
        for(;i<n;i++)b+=v[i]*v[i];
        b=sqrt(b);beta[j]=b;
        if(b<1e-14)return;
        // rotate state by copying old q and scaling new q in a single pass
        for(i=0;i<n;i++){old[i]=q[i];q[i]=v[i]/b;}
        last=b;
    }
}
