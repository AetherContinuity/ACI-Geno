"""Reduced-order heat recovery. Source temperature is a conservative
minimum over the recoverable stream, not merely its inlet temperature.
All powers MW; temperatures K. No calibrated defaults.
"""
from s1_market import finite

def recover_heat(*, source_mw, source_k, target_k, approach_k,
                 recovery_fraction, network_headroom_mw,
                 pump_limit_mwe, cop=None):
    for k,v in locals().copy().items():
        if k!="cop":
            finite(k,v,True)
    if min(source_k,target_k)<=0 or approach_k<=0 or recovery_fraction>1:
        raise ValueError("invalid thermal parameters")
    available=source_mw*recovery_fraction
    direct=0.
    pump=0.
    electric=0.
    if source_k>=target_k+approach_k:
        direct=min(available,network_headroom_mw)
    elif cop is not None:
        finite("COP",cop,True)
        hot=target_k+approach_k
        cold=source_k-approach_k
        if cold<=0 or not 1<cop<=hot/(hot-cold):
            raise ValueError("COP outside ideal thermodynamic bound")
        pump=min(available*cop/(cop-1),pump_limit_mwe*cop,network_headroom_mw)
        electric=pump/cop
    extracted=direct+pump-electric
    return dict(direct_mw=direct,pump_heat_mw=pump,pump_electric_mw=electric,
                accepted_heat_mw=direct+pump,source_extracted_mw=extracted,
                rejected_source_mw=max(0.,source_mw-extracted))
