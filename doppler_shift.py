import math
C=299792458.0

def shifted_wavelength(rest_m, velocity_m_s, relativistic=False):
 if not math.isfinite(rest_m) or rest_m<=0: raise ValueError('rest wavelength must be positive finite')
 if not math.isfinite(velocity_m_s) or abs(velocity_m_s)>=C: raise ValueError('velocity must be finite and subluminal')
 beta=velocity_m_s/C
 factor=math.sqrt((1+beta)/(1-beta)) if relativistic else 1+beta
 return rest_m*factor

def radial_velocity(rest_m, observed_m, relativistic=False):
 if rest_m<=0 or observed_m<=0: raise ValueError('wavelengths must be positive')
 ratio=observed_m/rest_m
 if relativistic: return C*(ratio*ratio-1)/(ratio*ratio+1)
 return C*(ratio-1)
