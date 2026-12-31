import numpy as np,sys
for n in sys.argv[1:]:
    try: d=np.loadtxt(n+'.txt')
    except Exception as e: print(n,e); continue
    t=d[:,0]; f={}; g=np.linspace(10e-3,t[-1],30000)
    for i,k in enumerate(['tx','tx2','rx','line','diff','out','msg']): f[k]=np.interp(g,t,d[:,2*i+1])
    cc=lambda a,b:np.corrcoef(a,b)[0,1]
    print(n,'end %.1f ms'%(t[-1]*1e3),'tx pp %.2f V'%np.ptp(f['tx']),'| tx-rx corr %.3f'%cc(f['tx'],f['rx']),'| line=-(m+tx) err %.4f'%np.std(f['line']+f['msg']+f['tx']),'| out pp %.3f'%np.ptp(f['out']),'| best corr(out,msg) %.3f'%max(abs(cc(np.roll(f['out'],-k),f['msg'])) for k in range(0,1000,20)))
