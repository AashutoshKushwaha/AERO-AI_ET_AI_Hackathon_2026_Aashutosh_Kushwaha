import json

class EnforcementAgent:
    @staticmethod
    def generate_dispatch_order(h3_zone: str, aqi: float, attribution: dict) -> str:
        primary_source = max(attribution, key=attribution.get)
        
        # Mocking an Agentic Workflow Decision Tree
        action_map = {
            'Vehicular Emissions': "Deploy Mobile Interceptor Vans at major traffic choke points. Enforce BS-VI compliance and issue instant challans for visibly polluting commercial diesel vehicles.",
            'Industrial Stacks': "Cross-reference live stack telemetry with CPCB norms. Dispatch rapid inspection team to check scrubbers and electro-static precipitators. Issue Section 5 closure notice if non-compliant.",
            'Biomass/Waste Burning': "Alert Municipal Ward Officer. Dispatch fire tenders and impose spot fines under Solid Waste Management Rules 2016.",
            'Meteorological Stagnation': "Initiate mechanical street sweeping and deploy anti-smog water cannons along arterial roads to settle suspended particulate matter."
        }
        
        protocol = action_map.get(primary_source, "Increase ambient monitoring frequency.")
        
        report = {
            "INCIDENT_ID": f"AERO-ACT-{h3_zone[:6].upper()}",
            "STATUS": "EXECUTIVE MANDATE GENERATED",
            "TARGET_ZONE": h3_zone,
            "CRITICALITY": "SEVERE" if aqi > 300 else "HIGH",
            "PRIMARY_DRIVER": f"{primary_source} ({attribution[primary_source]}%)",
            "IMMEDIATE_ACTION_PROTOCOL": protocol,
            "STATUTORY_AUTHORITY": "Air (Prevention and Control of Pollution) Act, 1981"
        }
        return json.dumps(report, indent=2)

class CitizenAdvisoryAgent:
    @staticmethod
    def get_multilingual_advisory(city: str, aqi: float) -> dict:
        if aqi > 300:
            eng = "Severe Air Pollution. Avoid outdoor exertion. N95 masks mandatory."
            kan = "ತೀವ್ರ ವಾಯು ಮಾಲಿನ್ಯ. ಹೊರಾಂಗಣ ಚಟುವಟಿಕೆಗಳನ್ನು ತಪ್ಪಿಸಿ. N95 ಮಾಸ್ಕ್ ಕಡ್ಡಾಯ."
            hin = "गंभीर वायु प्रदूषण। बाहरी गतिविधियों से बचें। N95 मास्क अनिवार्य है।"
        else:
            eng = "Moderate Air Quality. Sensitive groups should reduce prolonged outdoor exertion."
            kan = "ಸಾಧಾರಣ ವಾಯು ಗುಣಮಟ್ಟ. ಸೂಕ್ಷ್ಮ ಗುಂಪುಗಳು ಹೊರಾಂಗಣ ಪರಿಶ್ರಮವನ್ನು ಕಡಿಮೆ ಮಾಡಬೇಕು."
            hin = "मध्यम वायु गुणवत्ता। संवेदनशील लोग लंबे समय तक बाहर रहने से बचें।"
            
        return {"English": eng, "Kannada (Regional)": kan, "Hindi": hin}