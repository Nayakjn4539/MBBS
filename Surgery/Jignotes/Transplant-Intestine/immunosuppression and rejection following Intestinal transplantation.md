---
status: pending
tags: []
subject: Surgery
topic: Transplant-Intestine
up: 465
---

# immunosuppression and rejection following Intestinal transplantation

### **Immunosuppression and Rejection in Intestinal Transplantation**

Intestinal transplantation is widely considered the most challenging of abdominal organ transplants due to the high load of lymphoid tissue present in the graft, making it highly immunogenic. Consequently, it carries higher rates of both [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] and [[Hematopoetic Stem cell Transplantation|Graft-versus-host disease]] (GVHD) compared to other solid organs.

---

### **1. Immunosuppression Strategies**

Successful intestinal transplantation relies on a delicate balance between preventing rejection and avoiding infection (sepsis), which is the leading cause of death in these patients due to bacterial translocation across the gut mucosa.

#### **A. Induction Therapy**
This is intense immunosuppression administered at the time of surgery to prevent early acute rejection.
*   **Lymphocyte-depleting antibodies:**
    *   Antithymocyte globulin (ATG) [Rabbit or Horse].
    *   Alemtuzumab (Anti-CD52 monoclonal antibody).
*   **IL-2 Receptor Antagonists:**
    *   [[Basiliximab]] (Anti-CD25 monoclonal antibody).

#### **B. Maintenance Therapy**
Long-term suppression is required to maintain graft function. The standard is typically a "Triple Regimen":

| Drug Class | Agent | Mechanism/Notes |
| :--- | :--- | :--- |
| **Calcineurin inhibitors** | **[[Tacrolimus]]** | **Backbone of therapy.** Preferred over [[cyclosporine]] for intestinal transplants. |
| **Antimetabolites** | **[[Mycophenolate mofetil]]** | Inhibits purine synthesis; suppresses T and B cell proliferation. |
| **Corticosteroids** | **[[Prednisolone]]** | Anti-inflammatory and immunosuppressive. Often tapered over time. |

*   **mTOR inhibitors** (e.g., [[Sirolimus]], [[Everolimus]]) may be used later to allow reduction of calcineurin inhibitors, particularly to spare renal function.

---

### **2. Allograft Rejection**

Rejection is the most common complication and can manifest in three forms: Hyperacute, Acute, and Chronic.

#### **A. Acute Rejection**
*   **Timing:** Common within the first few months but can occur at any time.
*   **Pathophysiology:** Primarily [[Cell Mediated Immunity]] (Type IV hypersensitivity) involving recipient [[T-lymphocytes]] attacking the graft.
*   **Clinical Presentation:**
    *   Often non-specific.
    *   Fever.
    *   Abdominal pain/discomfort.
    *   Increased **stoma output** (high output ileostomy).
    *   Change in stoma color (dusky/dark).
    *   Bloody diarrhoea/stomal bleeding.
*   **Diagnosis:**
    *   **[[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|Endoscopy]]** via the stoma (ileoscopy) with mucosal biopsy is the gold standard.
    *   Findings: Mucosal edema, erythema, loss of villi, ulceration, and apoptosis of crypt cells.
*   **Treatment:**
    *   First-line: High-dose intravenous **pulsed steroids** (e.g., methylprednisolone).
    *   Steroid-resistant rejection: Antithymocyte globulin (ATG) or Alemtuzumab.

#### **B. Chronic Rejection**
*   **Timing:** Months to years after transplantation.
*   **Pathology:** Progressive fibrosis and scarring of the bowel wall and vasculature.
*   **Mechanism:** Both antibody-mediated and cell-mediated.
*   **Outcome:** Leads to graft failure and malnutrition; often requires re-transplantation or return to total parenteral nutrition.

#### **C. Hyperacute Rejection**
*   **Timing:** Minutes to hours.
*   **Mechanism:** Pre-formed antibodies (Type II hypersensitivity).
*   **Note:** Rare in modern practice due to cross-matching.

> [!warning] Diagram Alert
> Flowchart showing the management of acute rejection: Symptoms (High output) -> Endoscopy/Biopsy -> High Dose Steroids -> Response? (Yes: Taper; No: ATG/Alemtuzumab)

---

### **3. Graft-Versus-Host Disease (GVHD)**

Unlike kidney or heart transplants, the intestine contains a massive amount of donor lymphoid tissue (Peyer's patches, mesenteric nodes).
*   **Mechanism:** Active white blood cells (lymphocytes) from the **donor organ** attack the immunocompromised **recipient's tissues**.
*   **Incidence:** Higher in small bowel transplantation and [[Bone Marrow Examination and Biopsy|bone marrow transplantation]].
*   **Clinical Features:**
    *   Extensive skin **rash**.
    *   Diarrhea.
    *   Fever.
    *   Pancytopenia (bone marrow involvement).
    *   Liver dysfunction.
*   **Treatment:** Increase immunosuppression, though prognosis can be poor if severe.

---

### **4. Complications of Immunosuppression**

#### **A. Infections**
Due to the heavy immunosuppression required, patients are highly susceptible to opportunistic infections. Prophylaxis is critical.

| Pathogen Type | Common Organisms | Prophylaxis/Treatment |
| :--- | :--- | :--- |
| **Viral** | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV)<br>[[Epstein-Barr virus]] (EBV)<br>[[Adenovirus]] | [[Valganciclovir]]<br>[[Acyclovir\|Aciclovir]]<br>[[Valganciclovir\|Ganciclovir]] |
| **Fungal** | [[Candida Albicans\|Candida]] species<br>[[Aspergillus]] | [[Fluconazole]] |
| **Protozoal** | [[HIV  AIDS\|Pneumocystis jirovecii]] (PJP) | [[Antimicrobials\|Co-trimoxazole]] |
| **Bacterial** | Enteric flora (E. coli, Klebsiella) | Broad-spectrum antibiotics |

#### **B. Post-Transplant Lymphoproliferative Disease (PTLD)**
*   **Association:** Strongly linked to **Epstein-Barr virus (EBV)** infection.
*   **Pathophysiology:** Uncontrolled proliferation of B-cells due to T-cell suppression.
*   **Presentation:** Lymphadenopathy, fever, weight loss, masses in the graft or elsewhere.
*   **Management:**
    *   Reduction of immunosuppression.
    *   [[Rituximab]] (Anti-CD20 monoclonal antibody).
    *   Chemotherapy (e.g., CHOP regimen) for aggressive lymphomas.

---

### **Summary of Key Challenges**

*   **Rejection vs. Infection:** The therapeutic window is narrow; treating rejection increases infection risk, and treating infection requires lowering immunosuppression, risking rejection.
*   **Monitoring:** Frequent endoscopic surveillance via the ileostomy is mandatory to detect early rejection before mucosal barrier breakdown leads to sepsis.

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
