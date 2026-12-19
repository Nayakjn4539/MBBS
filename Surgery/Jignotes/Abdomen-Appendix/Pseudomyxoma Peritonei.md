---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Appendix
up: 369
---

# Pseudomyxoma Peritonei

### Definition
**Pseudomyxoma Peritonei (PMP)** is a rare, progressive clinical syndrome characterized by the dissemination of mucus-producing tumour cells within the peritoneal cavity. This results in the accumulation of copious amounts of mucinous ascites (gelatinous fluid), often referred to as **"Jelly Belly"**.

### Aetiology and Pathogenesis
The vast majority of PMP cases originate from a **perforated mucinous neoplasm of the appendix**.
*   **Primary Site:** Appendix (most common).
*   **Other Sites:** Rare origins include the ovary (mucinous carcinoma), colon, stomach, [[pancreas]], or urachus.
    *   *Note:* Historically, ovarian origin was considered common, but immunophenotyping suggests most ovarian involvement is actually metastatic spread from an appendiceal primary (Krukenberg-like spread).
*   **Mechanism:**
    1.  Rupture of a **Low-Grade Appendiceal Mucinous Neoplasm (LAMN)** or mucocele.
    2.  Release of epithelial cells and mucin into the peritoneal cavity.
    3.  **Redistribution Phenomenon:** Tumor cells follow the flow of peritoneal fluid and gravity. They typically implant at sites of fluid absorption (omentum, undersurface of diaphragm) and dependent areas (pelvis, right retrohepatic space).
    4.  **Sparing:** The mobile small bowel is often spared from extensive implantation due to its constant peristaltic motion, which prevents cell adherence.

### Classification (PSOGI Consensus)
The **Peritoneal Surface Oncology Group International (PSOGI)** classification is the standard for reporting PMP and appendiceal neoplasia.

| Classification | Histological Description | Prognosis |
| :--- | :--- | :--- |
| **Acellular Mucin** | Mucin deposits with **no** epithelial cells seen in the peritoneum. | Best prognosis; often requires no further treatment after appendicectomy if margins are clear. |
| **Low-Grade Mucinous Carcinoma Peritonei** | Low cellularity with minimal cytological atypia (formerly DPAM - Disseminated Peritoneal Adenomucinosis). | Good prognosis; indolent course. |
| **High-Grade Mucinous Carcinoma Peritonei** | High cellularity, moderate-to-severe atypia (formerly PMCA - Peritoneal Mucinous Carcinomatosis). | Aggressive; poorer prognosis. |
| **High-Grade with Signet Ring Cells** | Presence of signet ring cells (>50% component). | Very poor prognosis. |

### Clinical Features
The presentation is often insidious and vague.
*   **Abdominal Distension:** Progressive increase in abdominal girth (most common symptom).
*   **Abdominal Pain:** Vague, chronic discomfort.
*   **"Jelly Belly":** A feeling of a doughy or semi-solid abdomen on palpation.
*   **New Onset Hernia:** Diagnosis is often made incidentally during repair of an [[Inguinal Hernia]] or umbilical hernia when a gelatinous sac is encountered.
*   **Appendicitis-like symptoms:** If the primary tumor obstructs the appendix lumen before extensive spread.
*   **Ovarian Mass:** In females, may mimic ovarian cancer (Krukenberg tumor).

#### Physical Signs
*   **Dullness:** Unlike fluid [[ascites]], the dullness on percussion is **not shifting** because the mucin is gelatinous and loculated.
*   **Omental Cake:** Palpable upper abdominal mass due to infiltration of the greater omentum.

### Investigations
*   **CT Scan Abdomen/Pelvis:** The diagnostic modality of choice.
    *   **Scalloping:** Indentation of the liver and spleen surfaces by mucinous implants.
    *   **Centralization of Bowel:** Bowel loops are pushed to the center of the abdomen by peripheral mucin accumulation.
    *   **Calcifications:** Often seen in the mucinous deposits.
*   **Tumour Markers:** Used for baseline and follow-up.
    *   Carcinoembryonic antigen (CEA)
    *   CA 19-9
    *   CA-125 (usually associated with ovarian pathology but raised here due to peritoneal irritation).
*   **Histopathology:** Definitive diagnosis via biopsy (often laparoscopic).
*   **Immunohistochemistry:** Usually **CK20 positive** and **CK7 negative** (supports appendiceal origin).

> [!warning] Diagram Alert
> CT scan cross-section showing 'scalloping' of the liver surface by hypodense mucinous ascites

### Management
The gold standard treatment is a combination of radical surgery and regional chemotherapy. This strategy is often referred to as the **Sugarbaker Technique**.

#### 1. Cytoreductive Surgery (CRS)
The goal is **macroscopic complete resection** (removing all visible tumor). This involves extensive peritonectomy procedures:
*   **Right Hemicolectomy:** To remove the primary appendiceal tumor.
*   **Greater Omentectomy** and **Lesser Omentectomy**.
*   **Splenectomy**.
*   **Cholecystectomy**.
*   **Peritonectomy:** Stripping the parietal peritoneum from the pelvis, diaphragm, and paracolic gutters.
*   **Pelvic Organ Resection:** Often requires [[hysterectomy]] and bilateral salpingo-oophorectomy in women; occasionally rectosigmoid resection.

**Completeness of Cytoreduction (CC) Score:**
*   **CC-0:** No visible disease remaining (Optimal).
*   **CC-1:** Nodules < 2.5 mm remaining.
*   **CC-2:** Nodules 2.5 mm – 2.5 cm.
*   **CC-3:** Nodules > 2.5 cm.

#### 2. Hyperthermic Intraperitoneal Chemotherapy (HIPEC)
Performed immediately after CRS while the patient is still in the operating theatre.
*   **Mechanism:** Direct instillation of heated chemotherapy into the peritoneal cavity.
*   **Agents:** [[Mitomycin C]], [[Oxaliplatin]], or [[5-Fluorouracil]].
*   **Temperature:** Heated to **41–43°C**.
*   **Rationale:**
    *   Heat has a direct cytotoxic effect on tumor cells.
    *   Heat increases the penetration depth of the chemotherapy into residual microscopic disease.
    *   High local concentration with minimal systemic toxicity (peritoneal-plasma barrier).

#### 3. Palliative Management
If the disease is too extensive for CRS or the patient is unfit:
*   **Debulking Surgery:** To relieve obstruction or massive distension.
*   **Intraperitoneal Mucolytics:** Agents like [[dextran]] or urokinase to dissolve mucus (limited efficacy).
*   **Systemic Chemotherapy**.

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
