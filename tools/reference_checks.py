"""Independent Python reference checks; does NOT execute Blood code."""
import math
import statistics
import unittest

def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))

def price(s, k, t, r, q, vol, call=True):
    a, b = s * math.exp(-q*t), k * math.exp(-r*t)
    if t == 0 or vol == 0:
        return max(0, a-b if call else b-a)
    d1 = (math.log(s/k) + (r-q+vol**2/2)*t) / (vol*math.sqrt(t))
    d2 = d1 - vol*math.sqrt(t)
    return a*cdf(d1)-b*cdf(d2) if call else b*cdf(-d2)-a*cdf(-d1)

class ReferenceTests(unittest.TestCase):
    def test_bsm(self):
        self.assertAlmostEqual(price(100,100,1,.05,.02,.2),9.227005508154036,places=12)
        self.assertAlmostEqual(price(100,100,1,.05,.02,.2,False),6.330080627549918,places=12)
    def test_zero_vol(self):
        self.assertAlmostEqual(price(100,100,1,.05,.02,0),2.896924880604118,places=12)
    def test_normal(self):
        self.assertAlmostEqual(cdf(1.96),.9750021048517795,places=14)
        self.assertTrue(math.isclose(cdf(-8),6.220960574271819e-16,rel_tol=1e-13))
    def test_parity_and_bounds(self):
        count = 0
        for s in (50, 80, 100, 120, 200):
            for t in (.02,.25,1,5):
                for r in (-.02,0,.05):
                    for vol in (.01,.1,.2,.5,2):
                        c,p = (price(s,100,t,r,.02,vol,flag) for flag in (True,False))
                        a,b=s*math.exp(-.02*t),100*math.exp(-r*t)
                        self.assertAlmostEqual(c-p,a-b,places=10)
                        self.assertGreaterEqual(c+1e-12,max(a-b,0))
                        self.assertGreaterEqual(p+1e-12,max(b-a,0))
                        self.assertLessEqual(c,a+1e-12)
                        self.assertLessEqual(p,b+1e-12)
                        count+=1
        self.assertEqual(count,300)
    def test_stats(self):
        xs=[2,4,4,4,5,5,7,9]
        self.assertEqual(statistics.mean(xs),5)
        self.assertEqual(statistics.pvariance(xs),4)
        self.assertAlmostEqual(statistics.variance(xs),32/7)
        self.assertAlmostEqual(statistics.stdev([-.01,0,.01])*math.sqrt(252),.15874507866387544)
    def test_greeks(self):
        s,k,t,r,q,v=100,100,1,.05,.02,.2
        a,b=s*math.exp(-q*t),k*math.exp(-r*t)
        d1=(math.log(s/k)+(r-q+v*v/2)*t)/(v*math.sqrt(t))
        d2=d1-v*math.sqrt(t)
        pdf=math.exp(-d1*d1/2)/math.sqrt(2*math.pi)
        delta=math.exp(-q*t)*cdf(d1)
        gamma=math.exp(-q*t)*pdf/(s*v*math.sqrt(t))
        vega=a*pdf*math.sqrt(t)
        rho=t*b*cdf(d2)
        theta=-a*pdf*v/(2*math.sqrt(t))-r*b*cdf(d2)+q*a*cdf(d1)
        h=.001
        f=lambda *args: price(*args)
        c=f(s,k,t,r,q,v)
        up,down=f(s+h,k,t,r,q,v),f(s-h,k,t,r,q,v)
        self.assertLess(abs(delta-(up-down)/(2*h)),1e-7)
        self.assertLess(abs(gamma-(up-2*c+down)/h**2),1e-6)
        self.assertLess(abs(vega-(f(s,k,t,r,q,v+h)-f(s,k,t,r,q,v-h))/(2*h)),1e-3)
        self.assertLess(abs(rho-(f(s,k,t,r+h,q,v)-f(s,k,t,r-h,q,v))/(2*h)),1e-3)
        self.assertLess(abs(theta-(f(s,k,t-h,r,q,v)-f(s,k,t+h,r,q,v))/(2*h)),1e-5)

if __name__ == "__main__":
    unittest.main(verbosity=2)

