const p=+v.p,o=+v.o,z=+v.z,n=p+o+z,fee=6*p+4*o,delta=2*p-4*z,b=data.find(r=>r.period===v.w),mean=n?fee/n:0,
share=x=>n?pct(x*100/n):"—",dir=delta>0?"above":delta<0?"below":"equal to"
view([["Your base toll · AED",f(fee)],["Your mean · AED",n?f(mean):"—"],["Network mean · AED",f(b.mean_aed)]],
(n?"Your total is "+(delta?"AED "+f(Math.abs(delta))+" ":"")+dir+" a flat AED 4 per classified trip. "+(delta>0?"The peak premium still exceeds the zero-rate offset by the value of "+f(delta/4)+" zero-rate trips at AED 4 each. ":""):"Enter at least one trip. ")+"Before VAT. Use trips already classified by tariff. The network comparison uses "+v.w+" and excludes other crossings.",
["Measure","Your mix","Salik network"],[["AED 6 share",share(p),pct(b.peak_pct)],["AED 4 share",share(o),pct(b.off_peak_pct)],["AED 0 share",share(z),pct(b.zero_pct)],["Per 100 trips · AED",n?f(100*mean):"—",f(100*b.mean_aed)],["Premium offset",p?pct(200*z/p):"—",pct(b.offset_pct)]])
