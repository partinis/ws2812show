"""Optional imports for projects that explicitly register pattern classes.

Copy/adapt this list into your app's existing registry. Do not blindly replace
an existing registry; preserve its current classes and append NEW_PATTERNS.
"""
from .aurora import Aurora
from .plasma import Plasma
from .matrix_rain import MatrixRain
from .comet import Comet
from .twin_comets import TwinComets
from .bouncing_balls import BouncingBalls
from .fireflies import Fireflies
from .starfield import Starfield
from .ocean_tide import OceanTide
from .lava_lamp import LavaLamp
from .police_lights import PoliceLights
from .emergency_flash import EmergencyFlash
from .theater_marquee import TheaterMarquee
from .rainbow_chase import RainbowChase
from .color_wave import ColorWave
from .water_ripple import WaterRipple
from .sparkler import Sparkler
from .meteor_shower import MeteorShower
from .rocket_burst import RocketBurst
from .sunrise import Sunrise
from .sunset_gradient import SunsetGradient
from .candy_cane import CandyCane
from .heartbeat import Heartbeat
from .dual_scanner import DualScanner
from .kaleidoscope import Kaleidoscope
from .lightning_storm import LightningStorm
from .nebula import Nebula
from .ember_glow import EmberGlow
from .prism_sweep import PrismSweep
from .diamond_dust import DiamondDust

NEW_PATTERNS = [
    Aurora, Plasma, MatrixRain, Comet, TwinComets, BouncingBalls, Fireflies,
    Starfield, OceanTide, LavaLamp, PoliceLights, EmergencyFlash,
    TheaterMarquee, RainbowChase, ColorWave, WaterRipple, Sparkler,
    MeteorShower, RocketBurst, Sunrise, SunsetGradient, CandyCane, Heartbeat,
    DualScanner, Kaleidoscope, LightningStorm, Nebula, EmberGlow, PrismSweep,
    DiamondDust,
]
