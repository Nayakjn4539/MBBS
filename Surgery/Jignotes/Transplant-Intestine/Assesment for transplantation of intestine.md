---
status: pending
tags: []
subject: Surgery
topic: Transplant-Intestine
up: 462
---
# Assesment for transplantation of intestine

# Assessment for Intestinal Transplantation

Assessment for intestinal transplantation is a complex, high-stakes process designed to identify patients with irreversible intestinal failure who have developed life-threatening complications from parenteral nutrition (PN) or who have anatomically unresectable intra-abdominal pathology.

### The Multidisciplinary Team (MDT) Approach
The assessment is not performed by a single surgeon but requires a specialized team to evaluate the patient's physiological, anatomical, and psychological suitability.

**Core Team Members:**
*   **Transplant Surgeons**
*   **Intestinal Failure Physicians** (Gastroenterologists)
*   **Hepatologists** (to assess IFALD)
*   **Transplant Anaesthetists**
*   **Radiologists** (vascular and visceral imaging)
*   **Infectious Disease Physicians**
*   **Psychiatrists/Psychologists**
*   **Dieticians**
*   **Transplant Specialist Nurses**

---

### Indications for Assessment (Failure of Parenteral Nutrition)
The primary indication for assessment is irreversible intestinal failure where total parenteral nutrition (TPN) has failed. The specific criteria for "failure of PN" are often categorized as follows:

**1. Intestinal Failure Associated Liver Disease (IFALD)**
*   Overt liver failure.
*   [[Chronic Liver Disease|Cirrhosis]] or extensive fibrosis confirmed by [[liver biopsy]].
*   Elevated [[bilirubin]] and portal hypertension (splenomegaly, thrombocytopenia, varices).

**2. Loss of Venous Access**
*   Thrombosis of two or more central veins (subclavian, jugular, or femoral).
*   Inability to maintain central venous access for feeding.

**3. Recurrent Catheter-Related Sepsis**
*   Two or more episodes of systemic sepsis per year requiring hospitalization.
*   Single episode of fungemia.
*   Septic shock or [[acute respiratory distress syndrome]] (ARDS) related to line sepsis.

**4. Severe Fluid and Electrolyte Disturbances**
*   Frequent dehydration despite maximal medical therapy.

**5. Intra-abdominal Pathology (Specific Indications)**
*   Extensive [[desmoid tumours]].
*   Extensive mesenteric vascular disease (e.g., acute mesenteric ischemia).
*   Unresectable localized malignancy (e.g., neuroendocrine tumours, [[pseudomyxoma peritonei]]) - *Note: This requires careful selection in a multicenter forum*.

**Mnemonic for Indications: S.L.I.P.**
*   **S**epsis (Recurrent line infections/fungemia)
*   **L**iver failure (IFALD)
*   **I**mpending loss of venous access
*   **P**athology (Desmoids/massive ischemia)

---

### Key Components of Pre-Transplant Assessment

The assessment process must answer three critical questions: Is the patient a candidate? What organs are needed? Is the anatomy suitable?

#### 1. Assessment of Liver Status
Crucial for determining if the liver must be replaced alongside the intestine.
*   **Biochemistry:** Liver function tests (bilirubin, albumin, INR).
*   **Liver Biopsy:** Essential in patients on long-term PN or those with "ultra-short gut" to assess the degree of fibrosis/cirrhosis.
*   **Clinical Signs:** Assessment for stigmata of chronic liver disease and [[portal hypertension]].

#### 2. Vascular and Venous Mapping
Patients on long-term PN often have exhausted venous access.
*   **Detailed Venous Mapping:** Radiological assessment (Doppler US, CT venography) of the superior and inferior vena cava systems.
*   **Arterial Anatomy:** Assessment of the abdominal aorta, celiac axis, and superior mesenteric artery (SMA) to plan inflow for the graft.

#### 3. Gastrointestinal and Abdominal Anatomy
*   **Cross-sectional Imaging:** CT or MRI of the abdomen to define the anatomy.
*   **Hostile Abdomen:** Evaluation of previous surgeries, loss of domain, and extensive adhesions which make the explant (removal of native organs) technically challenging.
*   **Endoscopy:** Upper and lower GI endoscopy may be required to assess remaining mucosal health.

#### 4. Renal Function
*   Significant renal impairment is common due to chronic dehydration or oxalate nephropathy.
*   If severe, the inclusion of a kidney transplant in the cluster must be considered.

#### 5. Nutritional and Dietetic Review
*   Detailed anthropometry and assessment of nutritional reserves.
*   Review of current PN requirements and fluid balance.

#### 6. Psychosocial Assessment
*   Evaluation by a psychiatrist or psychologist.
*   Assessment of the patient’s ability to cope with the rigorous post-transplant medication regime and follow-up.
*   Evaluation of social support networks.

---

### Determination of Transplant Type

Based on the assessment findings, the specific type of graft required is determined.

| Transplant Type | Organs Included | Indication |
| :--- | :--- | :--- |
| **Isolated Intestinal Transplant** | Small intestine only (Jejunum/Ileum) | Irreversible IF with **preserved** liver function. |
| **Combined Liver-Intestine Transplant** | Liver + Small Intestine | Irreversible IF + Advanced IFALD (Cirrhosis/Fibrosis). |
| **Multivisceral Transplant** | Stomach + Duodenum + Pancreas + Intestine + Liver | Extensive abdominal pathology (e.g., portomesenteric thrombosis, diffusely diseased GI tract, Gardner's syndrome). |
| **Modified Multivisceral Transplant** | Stomach + Duodenum + Pancreas + Intestine (No Liver) | Diffuse GI pathology but **preserved** liver function. |

> [!warning] Diagram Alert
> anatomical illustration of the different graft types: Isolated Intestine vs. Combined Liver-Intestine vs. Multivisceral cluster

### Contraindications
While criteria evolve, general contraindications include:
*   Severe systemic infection (uncontrolled).
*   Metastatic malignancy (outside the specific indications).
*   Severe neurological impairment preventing rehabilitation.
*   Severe cardiopulmonary disease making the patient unfit for major surgery.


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
