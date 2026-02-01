from fastapi import FastAPI, Depends
from fastapi.responses import HTMLResponse
from app.models import ScanRequest
from app.middleware.auth import verify_api_key
from app.scanners.social import scan_social_profile
from app.scanners.website import scan_website_url
from app.scanners.osint import scan_darkweb_mentions
from app.ai.risk import ai_risk_score, ai_remediation
from app.utils.badge import generate_badge
from fastapi import Request
from app.billing.stripe_service import create_checkout_session
from app.billing.webhook import handle_webhook

app = FastAPI(title="CYBERDUDEBIVASH® PROFILE-THREAT-BEAST")

@app.post("/scan")
def scan(req: ScanRequest, api_key=Depends(verify_api_key)):
    findings = []
    findings += scan_social_profile(req.url)
    findings += scan_website_url(req.url)
    findings += scan_darkweb_mentions(req.url)

    score = ai_risk_score(findings)
    remediation = ai_remediation(findings)

    return {
        "target": req.url,
        "score": score,
        "findings": findings,
        "remediation": remediation
    }

@app.get("/badge/{domain}", response_class=HTMLResponse)
def badge(domain: str):
    return generate_badge(domain, 92)


@app.post("/billing/checkout")
def checkout(plan: str, email: str):
    if plan == "pro":
        price = os.getenv("STRIPE_PRICE_PRO")
    elif plan == "enterprise":
        price = os.getenv("STRIPE_PRICE_ENTERPRISE")
    else:
        raise HTTPException(status_code=400, detail="Invalid plan")

    url = create_checkout_session(price, email)
    return {"checkout_url": url}

@app.post("/billing/webhook")
async def stripe_webhook(request: Request):
    return await handle_webhook(request)
