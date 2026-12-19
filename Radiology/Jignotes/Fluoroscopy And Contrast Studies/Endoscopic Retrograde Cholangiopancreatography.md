---
status: pending
tags: []
subject: Radiology
topic: Fluoroscopy And Contrast Studies
up: 228
---

# Endoscopic Retrograde Cholangiopancreatography

# Endoscopic Retrograde Cholangiopancreatography (ERCP)

### Overview and Principle
Endoscopic Retrograde Cholangiopancreatography (ERCP) is an advanced, invasive fluoroscopic procedure that combines direct endoscopic visualization with radiographic imaging. A side-viewing endoscope is passed through the mouth, down the esophagus and stomach, and into the descending duodenum. Once the ampulla of Vater is identified, a catheter is introduced into the common bile duct (CBD) or the main pancreatic duct. A radiopaque contrast medium is then injected retrograde against the normal flow of bile or pancreatic juices, and fluoroscopic spot films are acquired. 

ERCP has virtually replaced intravenous cholangiography for the assessment of the extrahepatic biliary tree. Because it is an invasive procedure with inherent risks, its purely diagnostic role has largely been overtaken by MRCP (Magnetic Resonance Cholangiopancreatography). Today, ERCP is primarily utilized as a **therapeutic** modality.

---

### Diagnostic vs. Therapeutic Role
*   **Diagnostic:** Direct inspection of the duodenum and ampulla, allowing for targeted biopsies and accurate differentiation between stones, strictures, and tumors.
*   **Therapeutic:** Allows for immediate intervention without traversing the liver. Procedures include endoscopic sphincterotomy (using diathermy), stone extraction via a Dormia basket, contact lithotripsy, placement of plastic or metallic stents, and drainage of cysts. 

---

### Indications
ERCP is indicated for a wide variety of biliary and pancreatic pathologies:

**1. Biliary Indications**
*   **Choledocholithiasis (Bile Duct Stones):** ERCP is the gold standard for the extraction of CBD stones, with or without gallbladder stones, and often follows a sphincterotomy. Over 95% of common duct stones can be successfully removed.
*   **Biliary Strictures:** Used to evaluate and treat both benign and malignant strictures (e.g., cholangiocarcinoma). A stent can be placed across the stricture to relieve obstructive jaundice.
*   **Biliary Leaks:** Essential for diagnosing and treating bile leaks resulting from trauma or complications of surgery (e.g., post-laparoscopic cholecystectomy).
*   **Ampullary Carcinoma:** Allows for direct visualization and biopsy of the mass.
*   **Structural Disorders:** Useful in the management of Sphincter of Oddi dysfunction (SOD), benign papillary stenosis, choledochal fistulas, and choledochoceles (Type III choledochal cysts).

**2. Pancreatic Indications**
*   **Chronic Pancreatitis:** Fluoroscopy frequently reveals the classic ***chain of lakes*** appearance (irregular, alternating strictures and dilatations of the main pancreatic duct). ERCP allows for the removal of pancreatic duct stones and stent insertion to enhance drainage.
*   **Pancreatic Pseudocysts:** Allows for the trans-papillary drainage of fluid collections that communicate with the pancreatic duct.
*   **Pancreas Divisum:** Permits balloon dilatation of the minor papilla.

---

### Contraindications
*   **Altered Gastrointestinal Anatomy:** ERCP cannot be performed if the endoscope cannot reach the duodenum. This includes patients with previous surgeries like Roux-en-Y anastomoses, hepaticojejunostomies, or complete duodenal obstructions (e.g., from a pancreatic head tumor).
*   **Acute Pancreatitis:** Generally contraindicated due to the risk of exacerbating the inflammation. The *only exception* is acute gallstone pancreatitis caused by an impacted CBD stone, where emergency ERCP with sphincterotomy is life-saving.
*   **Uncorrected Coagulopathy:** Deranged clotting profiles must be corrected prior to the procedure due to the high risk of hemorrhage, especially if a sphincterotomy is required.

---

### Complications
ERCP carries a morbidity rate of up to 3% and a mortality rate of 0.1–1%. 

*Mnemonic to remember ERCP Complications:* **CHIP**
*   **C** - **Cholangitis (and Sepsis):** Overdistension of the ducts by contrast injection under pressure can push infected bile into the hepatic sinusoids and bloodstream.
*   **H** - **Hemorrhage:** A major risk following a diathermy sphincterotomy or the forceful extraction of impacted stones.
*   **I** - **Iatrogenic Pancreatitis:** The most notorious complication. Mechanical trauma to the ampulla or chemical irritation from contrast injected into the pancreatic duct can trigger severe acute pancreatitis.
*   **P** - **Perforation:** The duodenal wall or bile duct can be perforated by the endoscope, the guide-wire, or the sphincterotome.

---

### Comparison of Biliary Imaging Modalities
ERCP, MRCP, and PTC should not be seen as competitors, but rather as allies in evaluating the hepatobiliary system depending on the patient's anatomy and clinical needs.

| Modality | Nature | Advantages | Disadvantages | Main Clinical Role |
| :--- | :--- | :--- | :--- | :--- |
| **ERCP** <br>*(Endoscopic Retrograde Cholangiopancreatography)* | Invasive <br><br>- Diagnostic <br>- Therapeutic | - Direct visualization of ampulla <br>- Can biopsy mucosal lesions <br>- Interventions (stone extraction, stents) without traversing the liver | - Radiation exposure <br>- Risks of **CHIP** complications <br>- Fails if GI anatomy is altered (e.g., Roux-en-Y) | The **Gold Standard** for therapeutic biliary and pancreatic interventions. |
| **MRCP** <br>*(Magnetic Resonance Cholangiopancreatography)* | Non-Invasive <br><br>- Strictly Diagnostic | - Heavily T2-weighted images make static fluid (bile/pancreatic juice) hyperintense (bright) <br>- No radiation <br>- No contrast required | - Strictly diagnostic (no therapeutic capability) <br>- Susceptible to movement artifacts <br>- Cannot be used in patients with MRI contraindications (e.g., pacemakers) | The **Gold Standard** for initial non-invasive diagnosis of the biliary tree and pancreatic ducts. |
| **PTC** <br>*(Percutaneous Transhepatic Cholangiography)* | Invasive <br><br>- Diagnostic <br>- Therapeutic | - Can access the biliary tree directly through the liver <br>- Excellent when ERCP fails due to altered anatomy (e.g., Hepaticojejunostomy) or hilar strictures | - Requires liver puncture <br>- Risk of biliary peritonitis, hemorrhage, and pneumothorax | Alternative therapeutic access route when endoscopic approach is impossible. |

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
