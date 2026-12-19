---
status: pending
tags: []
subject: Surgery
topic: Transplant-Intestine
up: 463
---

# Surgical Techniques for Intestinal Transplantation

Intestinal transplantation is a complex procedure indicated for patients with complications of intestinal failure (such as IFALD or loss of venous access) or those who cannot tolerate parenteral nutrition. The surgical management is categorised based on the organs included in the graft.

### Types of Intestinal Transplants

The specific technique depends on the "cluster" of organs required:

1.  **Isolated Small Bowel Transplant:** Includes the jejunum and ileum. The graft vascular pedicle consists of the superior mesenteric artery (SMA) and the superior mesenteric vein (SMV).
2.  **Combined Liver and Small Bowel Transplant:** Includes the liver, jejunum, and ileum.
3.  **Multivisceral Transplant:** Includes the stomach, duodenum, pancreas, small bowel, and liver.
4.  **Modified Multivisceral Transplant:** Includes the stomach, duodenum, pancreas, and small bowel *without* the liver.

> [!warning] Diagram Alert
> Diagram showing the different types of visceral grafts: Isolated intestine (SMA/SMV pedicle), Liver-Intestine, and Multivisceral block

---

### 1. Donor Procurement (The Retrieval)

The retrieval process is critical to ensure organ viability. The organs are typically retrieved **en bloc** (as a single unit) to minimize vascular handling and preserve anatomical continuity.

*   **Vascular Control:** The superior mesenteric artery and coeliac axis are identified.
*   **Liver-containing grafts:** The venous outflow is the suprahepatic vena cava and infrahepatic vena cava.
*   **Intestine-only grafts:** The venous outflow is the portal vein or superior mesenteric vein.
*   **Preservation:** The organs are flushed with cold preservation solution (e.g., University of Wisconsin solution) via the aorta.
*   **Exenteration:** The organs are removed en bloc. Crucially, the donor iliac vessels are also removed to be used as vascular conduits during implantation.

---

### 2. Recipient Operation: The Explant

This phase can be technically challenging due to the "hostile abdomen" often found in these patients.

*   **Challenges:** [[Portal hypertension]], extensive adhesions from previous surgeries, and distorted anatomy.
*   **Procedure:**
    *   The diseased bowel (and liver/stomach/pancreas if a multivisceral transplant) is excised.
    *   In multivisceral transplants, this effectively involves a total abdominal evisceration.
    *   **Pre-operative embolisation** may be utilised to reduce blood loss during the explant in patients with severe portal hypertension.

---

### 3. Recipient Operation: Implantation and Vascular Reconstruction

The success of the graft depends on establishing high-flow arterial inflow and unobstructed venous outflow.

#### Arterial Inflow
*   **Site:** Usually the infrarenal aorta.
*   **Conduit Technique:** A section of the donor [[thoracic aorta]] or iliac artery is often used as a conduit.
*   **Carrel Patch:** A patch of the donor aorta containing the origins of the coeliac trunk and superior mesenteric artery is anastomosed to the conduit or directly to the recipient aorta.
*   **Intestine-only grafts:** The inflow is the SMA, which can be anastomosed directly to the recipient aorta or via a conduit.

> [!warning] Diagram Alert
> Drawing of the vascular anastomosis showing a 'Carrel patch' of donor aorta containing the SMA and Coeliac axis sutured to a conduit, which is then attached to the recipient infrarenal aorta

#### Venous Outflow
The venous drainage depends on whether the liver is included in the graft:

| Graft Type | Venous Drainage Technique | Physiological Consequence |
| :--- | :--- | :--- |
| **Liver-containing Graft** | Inferior vena cava (IVC) anastomosis (Suprahepatic and Infrahepatic or Piggyback). | Systemic drainage (Standard for liver transplant). |
| **Intestine-only Graft** | **Systemic:** Anastomosis to the recipient IVC or common iliac vein. | Bypasses the liver (First-pass metabolism lost). |
| **Intestine-only Graft** | **Portal:** Anastomosis to the recipient portal vein or superior mesenteric vein. | More physiologic (First-pass metabolism preserved) but technically harder. |

---

### 4. Gastrointestinal Reconstruction

Once vascular flow is established (reperfusion), the bowel is reconstructed to restore continuity.

*   **Proximal Anastomosis:**
    *   **Isolated Bowel:** Recipient jejunum or duodenum to donor jejunum.
    *   **Multivisceral:** Recipient oesophagus or stomach to donor stomach/jejunum.
*   **Distal Anastomosis:**
    *   Donor ileum or colon to the recipient colon/rectum.
*   **The Sentinel Loop (Chimney Ileostomy):**
    *   A distal segment of the transplanted ileum is brought out through the abdominal wall as a stoma (ileostomy).
    *   **Purpose:** This allows for easy endoscopic access to the graft for frequent biopsies to monitor for [[Keratoplasty#Graft Rejection|graft rejection]] and infection (e.g., CMV enteritis).
    *   This stoma is usually closed months later once graft function is stable.

---

### 5. Abdominal Wall Closure

Closure is often difficult due to **loss of domain** (the abdominal cavity has shrunk or the graft is edematous due to reperfusion injury).

*   **Techniques:**
    *   Primary closure (if possible).
    *   Component separation technique.
    *   Use of biological mesh.
    *   Skin-only closure (creating a ventral hernia to be repaired later).
    *   Abdominal wall transplantation (vascularized composite allograft) in extreme cases.

---

### Post-Operative Monitoring Specific to Surgery

*   **Graft Monitoring:** Frequent endoscopy via the chimney ileostomy to assess mucosal appearance (friability, ulceration) and take biopsies.
*   **Vascular Patency:** [[Doppler ultrasound]] to ensure the SMA and Portal/SMV are patent.
*   **Lymphatics:** Since lymphatic channels are disrupted, fat absorption is compromised initially (chylous ascites is a risk).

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
