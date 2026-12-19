---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 174
---

# Appendix - Appendiceal Carcinoma


Tumors of the vermiform appendix are rare, often found incidentally during appendicectomy for acute appendicitis. They display a diverse pathology ranging from benign neuroendocrine tumors to aggressive adenocarcinomas.

> [!warning] Diagram Alert
> Classification flowchart of Appendiceal Tumors dividing them into Neuroendocrine Tumors (NETs) and Epithelial Tumors (Mucinous, Non-mucinous/Adenocarcinoma, Goblet Cell Carcinoma)

---

### I. Neuroendocrine Tumors (NETs) of the Appendix
Formerly known as **Carcinoids**, these are the most common neoplasms of the appendix.

*   **Origin:** Arise from subepithelial neuroendocrine cells (Kulchitsky cells) located at the base of the intestinal crypts.
*   **Incidence:** Found in 0.3–0.9% of appendicectomy specimens.
*   **Location:** The majority (70%) are located in the **tip of the appendix**.
*   **Demographics:** Average age at presentation is 40–50 years; slightly more common in females.

#### Clinical Features
*   **Asymptomatic:** Most are incidental findings.
*   **Acute Appendicitis:** Luminal obstruction by the tumor can precipitate appendicitis.
*   **[[Stomach - Carcinoid Syndrome|Carcinoid Syndrome]]:** Extremely rare in appendiceal NETs unless there are extensive liver metastases. Symptoms include flushing, diarrhea, bronchospasm, and right-sided heart valvular lesions.

#### Diagnosis
*   **Histopathology:** Confirmatory.
*   **Immunohistochemistry:** Positive for **Chromogranin A** and **Synaptophysin**.
*   **Proliferative Index:** Classified as Grade 1–3 based on Ki-67 index and mitotic rate.

#### Management of Appendiceal NETs
Treatment is strictly governed by the size of the tumor, its location, and histological grading.

| Tumor Size | Surgical Management | Rationale/Notes |
| :--- | :--- | :--- |
| **< 1 cm** | **Appendicectomy** | Considered curative if fully resected. No further follow-up required. |
| **1 – 2 cm** | **Appendicectomy** (usually) | *Consider Right Hemicolectomy if:*<br>• Tumor at the base of the appendix.<br>• Invasion of the mesoappendix (>3mm).<br>• Vascular/lymphatic invasion.<br>• High tumor grade (Grade 2 or 3). |
| **> 2 cm** | **Right Hemicolectomy** | High risk of regional lymph node metastasis. Requires oncological resection. |

**Note on Follow-up:**
*   **< 1 cm:** None required.
*   **1–2 cm:** Single CT/MRI abdomen recommended to rule out regional/distant metastases.
*   **Nodal disease/High grade:** Requires long-term follow-up (CT/Biochemical markers).

---

### II. Epithelial Tumors
These are less common than NETs but biologically more aggressive. They are classified based on the production of mucin and cell type.

#### 1. Mucinous Neoplasms
This is a spectrum of disease ranging from benign mucoceles to invasive cancer.
*   **Low-grade Appendiceal Mucinous Neoplasm (LAMN):** The epithelium shows low-grade dysplasia. The appendix may become distended with mucin (Mucocele).
*   **High-grade Appendiceal Mucinous Neoplasm (HAMN):** Shows high-grade dysplasia but no infiltrative invasion.
*   **Mucinous Adenocarcinoma:** Invasive cancer producing abundant mucin.

**Complication: [[Pseudomyxoma Peritonei]] (PMP)**
*   **Pathophysiology:** Rupture or perforation of a mucinous tumor leads to the dissemination of mucin-producing epithelial cells throughout the peritoneal cavity.
*   **Presentation:** Progressive abdominal distension ("Jelly Belly"), intestinal obstruction, or ovarian masses (Krukenberg tumors).
*   **Management:**
    *   **Cytoreductive Surgery (CRS):** Radical removal of the peritoneum and all visible tumor deposits (peritonectomy).
    *   **Hyperthermic Intraperitoneal Chemotherapy (HIPEC):** Instillation of heated chemotherapy (e.g., Mitomycin C or Oxaliplatin) into the abdominal cavity during surgery to kill microscopic residual disease.

#### 2. Non-Mucinous Adenocarcinoma (Colonic Type)
*   **Behavior:** Biologically behaves like **[[colorectal cancer]]**.
*   **Associations:** Can be associated with a history of colitis.
*   **Treatment:** **Right Hemicolectomy** with lymph node dissection is the standard of care.
*   **Chemotherapy:** Adjuvant chemotherapy (e.g., 5-FU based) is used for node-positive disease, similar to colon cancer protocols.

#### 3. Goblet Cell Carcinoma (GCC)
*   **Nature:** Formerly called "Goblet Cell Carcinoid," but it is **not** a typical NET. It is a distinct entity with both neuroendocrine and glandular differentiation.
*   **Aggressiveness:** More aggressive than NETs but generally less aggressive than high-grade adenocarcinomas. It has a high propensity for peritoneal and nodal dissemination.
*   **Management:**
    *   These are treated as **adenocarcinomas**.
    *   **Right Hemicolectomy** is mandatory (simple appendicectomy is insufficient).
    *   Adjuvant chemotherapy is often required.

---

### III. Comparison Summary

| Feature | **Neuroendocrine Tumor (NET)** | **Mucinous Neoplasm / Adenocarcinoma** | **Goblet Cell Carcinoma** |
| :--- | :--- | :--- | :--- |
| **Origin** | Neuroendocrine (Kulchitsky) cells | Columnar Epithelium | Pluripotent stem cells (Mixed) |
| **Location** | Tip of appendix (70%) | Base or body | Variable |
| **Marker** | Chromogranin A, Synaptophysin | CEA, CA 19-9 | CEA, Neuroendocrine markers |
| **Primary Risk** | Metastasis (rare if small) | Rupture -> Pseudomyxoma Peritonei | Peritoneal/Nodal spread |
| **Surgery** | Size-dependent (<2cm = Appx; >2cm = Rt Hemi) | Right Hemicolectomy (or CRS+HIPEC for PMP) | Right Hemicolectomy |

---

### IV. Surgical Techniques

**Appendicectomy**
*   Appropriate for small NETs (<1cm).
*   Care must be taken to remove the mesoappendix to ensure lymph node sampling near the base.

**Right Hemicolectomy**
*   Indicated for:
    *   NETs > 2cm or with high-risk features.
    *   All Adenocarcinomas.
    *   Goblet Cell Carcinomas.
*   **Procedure:** Involves resection of the terminal ileum, caecum, ascending colon, and proximal transverse colon along with the associated mesentery and lymphatic drainage (ileocolic vessels).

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
