---
status: pending
tags: []
subject: Surgery
topic: Transplant-Intestine
up: 464
---

### Postoperative Management for Intestinal Transplantation

Management of the patient following intestinal transplantation is notoriously complex, carrying higher rates of complications than other solid organ transplants due to the high lymphoid load of the graft, the heavy bacterial load within the bowel lumen, and the need for potent [[immunosuppression]].

#### 1. Immediate Critical Care and Hemodynamics

The recipient operation is technically challenging, often involving "surgically hostile abdomens" due to previous surgeries, portal hypertension, and adhesions.

*   **Fluid and Electrolyte Balance:** Massive fluid shifts occur during and immediately after surgery. Meticulous replacement of fluids and electrolytes is essential to prevent hypovolemia and maintain graft perfusion.
*   **Coagulopathy Management:** Substantial blood loss and transfusion during the explant phase may result in severe [[Clotting Factors|coagulopathy]], requiring correction with blood products (FFP, platelets).
*   **Vascular Patency:** Regular [[Doppler ultrasound]] is mandatory to ensure the patency of the vascular anastomoses (specifically the superior mesenteric artery and portal vein or inferior vena cava).
*   **Respiratory Support:** Patients are typically ventilated initially. Extubation depends on hemodynamic stability and graft function.

> [!warning] Diagram Alert
> Illustration of the vascular anatomy of a multivisceral transplant showing arterial inflow from the aorta and venous outflow to the portal vein or IVC

---

#### 2. Immunosuppression Protocols

Because the intestine is highly immunogenic, aggressive immunosuppression is required to prevent acute cellular rejection.

*   **Induction Therapy:** Usually involves anti-lymphocyte antibodies such as [[Basiliximab]] (anti-CD25 monoclonal antibody) or Alemtuzumab (anti-CD52) to deplete T-cells immediately post-transplant.
*   **Maintenance Therapy:** Typically a triple-drug regimen:
    1.  **Calcineurin Inhibitors (CNI):** [[Tacrolimus]] is the mainstay. Levels must be monitored closely to balance efficacy against nephrotoxicity.
    2.  **Antiproliferative Agents:** [[Mycophenolate mofetil]] is commonly used.
    3.  **Corticosteroids:** [[Prednisolone]] is used but often tapered to minimize metabolic side effects.

---

#### 3. Monitoring for Graft Rejection

Rejection is the major hurdle in small bowel transplantation. It can be difficult to distinguish from infection or enteritis.

**Clinical Signs of Rejection:**
*   Fever
*   Abdominal pain or distension
*   Increased stoma output (high output)
*   Change in stoma color (dusky or dark)
*   Gastrointestinal bleeding

**Diagnostic Surveillance:**
*   **Stoma Observation:** The stoma acts as a "window" to the graft. Daily inspection of the mucosa is vital.
*   **Endoscopic Mucosal Biopsy (Ileoscopy):** This is the gold standard for monitoring. Biopsies are taken frequently via the stoma (e.g., twice weekly initially).
    *   *Pathology findings:* Blunting of villi, crypt destruction, exfoliation of mucosa, and inflammatory infiltrates.

| Feature | Acute Rejection | Viral Enteritis (e.g., CMV) |
| :--- | :--- | :--- |
| **Onset** | Early post-op or after reduction in meds | Variable |
| **Endoscopy** | Ulceration, blunted villi | Ulceration, viral inclusions |
| **Histology** | Crypt apoptosis, necrosis | Inclusion bodies, viral PCR positive |
| **Treatment** | Pulse steroids, increased immunosuppression | Antivirals (Ganciclovir), reduce immunosuppression |

---

#### 4. Infection Prophylaxis and Management

The disruption of the mucosal barrier and heavy immunosuppression make sepsis a leading cause of mortality.

*   **Bacterial:** Translocation of gut bacteria (E. coli, Klebsiella, Enterococcus) into the bloodstream is a constant risk. Broad-spectrum antibiotics are used perioperatively.
*   **Viral:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) and [[Epstein-Barr virus]] (EBV) are major threats.
    *   *Prophylaxis:* Ganciclovir or Valganciclovir is standard.
    *   *EBV Risk:* High risk of Post-transplant lymphoproliferative disease (PTLD) due to the high volume of donor lymphoid tissue in the gut mesentery.
*   **Fungal:** Candida and Aspergillus prophylaxis is standard due to the high risk of invasive fungal infections.

---

#### 5. Graft-Versus-Host Disease (GVHD)

Unlike other solid organs, the transplanted intestine contains a significant amount of donor lymphoid tissue (mesenteric lymph nodes and Peyer's patches). These donor lymphocytes can attack the recipient.

*   **Incidence:** Occurs in small intestinal and multivisceral transplants.
*   **Clinical Features:**
    *   Skin rash (often starting on palms/soles)
    *   Diarrhea
    *   Fever
    *   Pancytopenia
    *   Liver dysfunction
*   **Management:** Increased immunosuppression, though this increases the risk of sepsis.

---

#### 6. Nutritional Support

*   **Total Parenteral Nutrition (TPN):** Continued in the immediate post-operative period until graft function returns.
*   **Enteral Feeding:** Started gradually once motility recovers.
*   **Transition:** The goal is to wean off TPN as enteral absorption improves. However, some patients may require long-term supplementation if the graft length is insufficient or function is suboptimal.

---

#### 7. Surgical Complications

*   **Vascular Thrombosis:** Hepatic artery or superior mesenteric artery thrombosis can lead to graft loss.
*   **Anastomotic Leaks:** Can occur at the bowel connections, leading to peritonitis and abscess formation.
*   **Lymphatic Leaks:** Disruption of the lymphatics in the mesentery can cause chylous ascites, requiring drainage and dietary modification (medium-chain triglycerides).

> [!warning] Diagram Alert
> Flowchart showing the decision matrix for fever in an intestinal transplant patient: Differentiate between Line Sepsis, Bacterial Translocation, Rejection, and CMV

### Mnemonic for Intestinal Transplant Complications: **"BOWEL"**

*   **B**leeding (Coagulopathy/Anastomotic)
*   **O**bstruction (Adhesions/Strictures)
*   **W**hite cell attack (Rejection or GVHD)
*   **E**nteric Leaks (Anastomotic breakdown)
*   **L**ymphoproliferative Disease (PTLD/EBV)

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
