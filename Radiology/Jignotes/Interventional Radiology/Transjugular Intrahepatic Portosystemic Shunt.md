---
status: pending
tags: []
subject: Radiology
topic: Interventional Radiology
up: 217
---

# Transjugular Intrahepatic Portosystemic Shunt

# Transjugular Intrahepatic Portosystemic Shunt (TIPS)

**Transjugular Intrahepatic Portosystemic Shunt (TIPS)** is a lifesaving interventional radiological procedure designed to reduce portal venous pressure. It involves the creation of an artificial image-guided connection (a shunt) between a major hepatic vein (typically the right hepatic vein) and a major intrahepatic branch of the portal vein. This allows blood to bypass the high-resistance cirrhotic liver parenchyma, effectively decompressing the portal system.

First successfully performed by Richter in Germany in 1988, TIPS has largely replaced open surgical portosystemic shunting for the management of severe portal hypertension complications. 

### Indications for TIPS

To easily remember the core indications for TIPS, use the mnemonic **VAB** (TIPS is truly ***VAB*-ulous** for portal hypertension!):

*   **V — Variceal Bleeding:** Recurrent or acutely bleeding gastrointestinal varices (oesophageal or gastric) that have failed to respond to endoscopic therapies like sclerotherapy or banding.
*   **A — Ascites:** Intractable, medically refractory ascites in patients with chronic liver disease.
*   **B — Budd-Chiari Syndrome:** A condition characterized by the obstruction of hepatic venous outflow, where TIPS serves to bypass the occluded hepatic veins.

### Pre-Procedural Assessment

Thorough imaging evaluation is mandatory prior to attempting a TIPS procedure to ensure anatomical feasibility and patient safety.

*   **Doppler Ultrasound:** The primary modality used to verify the presence of chronic liver disease and to assess the exact patency and flow direction of the portal vein, hepatic veins, and the Inferior Vena Cava (IVC). 
*   **Contraindications & Challenges:** Cavernous transformation of the portal vein or extensive portal vein thrombosis may strictly preclude the placement of a TIPS, unless there is a notably large and suitably placed collateral vessel available for access.

### The TIPS Procedure: Step-by-Step

The technical success rate for a TIPS procedure is high, reaching approximately 90% in experienced hands.

1.  **Venous Access:** The procedure typically begins with ultrasound-guided puncture of the right internal jugular vein.
2.  **Hepatic Vein Cannulation:** A guiding catheter is advanced through the superior vena cava, right atrium, and IVC into the right hepatic vein.
3.  **Portal Vein Localization:** To reliably visualize the portal vein, a "wedge hepatic vein injection" is performed. **Carbon dioxide ($CO_2$)** is an incredibly useful 'negative' contrast agent in these compromised patients to accurately outline the portal venous system without renal toxicity.
4.  **Tract Creation:** A specialized catheter-needle assembly is pushed from the right hepatic vein directly through the liver parenchyma into the right portal vein under combined fluoroscopic and ultrasound guidance. 
5.  **Tract Dilation:** The newly created parenchymal tract is dilated using an angioplasty balloon.
6.  **Stent Deployment:** The tract is maintained by deploying an expanding metallic stent (at least 10 mm in diameter and of appropriate length) across the liver tissue, definitively bridging the portal and hepatic veins.
7.  **Pressure Measurement and Embolization:** Portal venous pressures are meticulously measured before and after shunt creation. The physiological goal is to reduce the portal pressure to **10–15 mmHg**. If massive gastric varices are present, they can be concurrently embolized using steel coils to immediately halt bleeding.

### Complications

To remember the major complications of TIPS, use the mnemonic **THE**:
*   **T**hrombosis of the shunt.
*   **H**epatic Encephalopathy.
*   **E**ndothelial hyperplasia (leading to stenosis).

| Complication Category | Specific Findings & Explanations |
| --- | --- |
| **Neurological** | <br> • **Hepatic Encephalopathy:** Occurs because ammonia and other gut-derived toxins now bypass the liver's detoxification pathways directly into the systemic circulation. |
| **Shunt Dysfunction** | <br> • **Stent Thrombosis:** Acute occlusion can occur due to technical factors or underlying hypercoagulability. <br> • **Intimal (Endothelial) Hyperplasia:** A chronic response that leads to progressive narrowing (stenosis) and eventual occlusion of the stent over time. |
| **Mortality** | <br> • The procedure carries a 1–3% direct procedure-related mortality rate, and a 30-day mortality rate of roughly 15% due to the severe underlying liver disease of these patients. |

### Post-TIPS Surveillance and Follow-Up

Regular surveillance is absolutely critical to ensure shunt patency, as clinically silent stenoses are common. **Doppler Ultrasound** is the modality of choice for routine follow-up.

**Key Doppler Ultrasound Diagnostic Criteria for TIPS Dysfunction:**
*   **Complete Occlusion:** The absolute absence of detectable flow within the stent is definitively diagnostic of shunt occlusion.
*   **Hepatic Vein Stenosis/Shunt Narrowing:** 
    *   A peak stent velocity dropping to **< 60 cm/s**.
    *   **Flow Reversal:** Reversal of blood flow in the proximal portion of the native hepatic vein.
    *   **The Best Detector Over Time:** A temporal change (either an increase or a decrease) of **50 cm/s** in the peak stent velocity between consecutive scans. This has a high sensitivity (93%) and specificity (77%) for significant stenosis.

*Note on MRI Follow-Up:* While MRI can evaluate the liver, the presence of the metallic TIPS prosthesis creates a localized area of significant signal drop-out (susceptibility artifact) on all MRI sequences, rendering direct intra-stent flow evaluation difficult.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
