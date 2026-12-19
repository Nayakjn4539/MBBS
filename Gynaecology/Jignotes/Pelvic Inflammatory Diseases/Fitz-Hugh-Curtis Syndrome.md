---
status: pending
tags: []
subject: Gynaecology
topic: Pelvic Inflammatory Diseases
up: 222
---
# Fitz-Hugh-Curtis Syndrome

### Fitz-Hugh-Curtis Syndrome (Perihepatitis)

**Fitz-Hugh-Curtis Syndrome (FHCS)** is a rare but distinct complication of [[Pelvic Inflammatory Disease]] (PID) characterized by inflammation of the liver capsule (Glisson's capsule) and the adjacent peritoneum, without the involvement of the hepatic parenchyma. It is historically and clinically significant as a cause of **Right Upper Quadrant (RUQ)** pain in sexually active women.

#### Etiology and Pathogenesis
The syndrome arises as an extrapelvic manifestation of PID.
*   **Causative Organisms:**
    *   *[[Chlamydia trachomatis]]* (Most common association).
    *   *[[Neisseria gonorrhoeae]]* (Classical association).
    *   Polymicrobial flora associated with [[Bacterial Vaginosis]] may occasionally be involved.
*   **Mechanism of Spread:**
    *   **Direct Intraperitoneal Spread:** Bacteria ascend from the cervix $\rightarrow$ endometrium $\rightarrow$ fallopian tubes $\rightarrow$ peritoneal cavity. Infected material tracks up the **right paracolic gutter** to the subdiaphragmatic space due to negative intrathoracic pressure and fluid dynamics.
    *   **Lymphatic Spread:** Infection spreads via the retroperitoneal lymphatics to the liver capsule.
    *   **Hematogenous Spread:** Rare, but possible.

#### Clinical Features
The presentation can be acute or chronic. The hallmark is the disparity between the severity of the RUQ pain and the often mild or silent pelvic symptoms.

*   **Acute Phase:**
    *   **RUQ Pain:** Sudden onset, sharp, and pleuritic (worsens with coughing, sneezing, or deep breathing).
    *   **Referred Pain:** Pain may radiate to the **right shoulder** or neck due to irritation of the phrenic nerve (C3, C4, C5) supplying the diaphragm.
    *   **Liver Tenderness:** Marked tenderness over the liver area during palpation.
    *   **PID Symptoms:** Lower abdominal pain, vaginal discharge, or fever may be present but can be subtle or overshadowed by the abdominal pain.
    *   **Friction Rub:** A "creaking" sound (friction rub) may be auscultated over the anterior costal margin (rare sign).

*   **Chronic Phase:**
    *   Persistent dull ache or discomfort in the right upper abdomen.
    *   Result of adhesion formation.

> [!warning] Diagram Alert
> Illustration showing the ascending route of infection from the pelvis up the right paracolic gutter to the liver, and the formation of adhesions between the liver surface and the diaphragm

#### Diagnostic Findings
Diagnosis is often clinical but confirmed via visualization or exclusion of other causes.

| Modality | Findings | Notes |
| :--- | :--- | :--- |
| **Laparoscopy** | **Violin-string adhesions** | **Gold Standard**. Visualization of fibrinous bands between the liver capsule and the diaphragm/anterior abdominal wall. |
| **Laboratory** | Normal LFTs | **Crucial Differentiator.** Hepatic parenchyma is unaffected, so [[Alanine transaminase\|ALT]] and [[Aspartate transaminase\|AST]] are usually normal. ESR and [[C-Reactive Protein\|CRP]] are elevated. |
| **Ultrasound/CT** | Capsule thickening | May show capsular enhancement, fluid in the hepatorenal pouch (Morison's pouch), or "violin strings" (rarely visible on USG). |
| **Microbiology** | Positive NAAT/Culture | Swabs from the cervix or urethra may test positive for *Chlamydia* or *Gonorrhea*. |

> **Note:** The "Violin-string" adhesions are the classical pathognomonic sign seen during surgery/laparoscopy.

#### Differential Diagnosis
It is essential to differentiate FHCS from other causes of RUQ pain.

1.  **[[Acute Cholecystitis]]:** Usually associated with gallstones; pain radiates to the scapula; LFTs may be abnormal.
2.  **Viral Hepatitis:** Marked elevation of liver enzymes; systemic viral symptoms; jaundice.
3.  **[[Pyelonephritis]]:** Costovertebral angle tenderness; urinary symptoms; abnormal urine analysis.
4.  **[[Pneumonia]]/Pleurisy:** Respiratory symptoms prominent; consolidation on Chest X-ray.
5.  **Appendicitis:** Specifically retrocecal appendicitis can mimic RUQ pain (though usually RLQ).

#### Management
Treatment focuses on curing the underlying infection and managing pain.

**1. Medical Management (Primary Approach):**
*   **Antibiotics:** Regimen is identical to the treatment for **Acute PID**.
    *   **CDC Guidelines:** [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] (single IM dose) + [[Doxycycline]] (oral for 14 days) + [[Metronidazole]] (oral for 14 days).
    *   Early treatment prevents the formation of dense adhesions.
*   **Analgesics:** NSAIDs for pain relief.

**2. Surgical Management:**
*   Indicated only if pain is refractory to medical treatment.
*   **Lysis of Adhesions (Adhesiolysis):** Laparoscopic destruction of the perihepatic "violin string" adhesions to relieve mechanical tension.

---
### **Mnemonic for Fitz-Hugh-Curtis Syndrome**

**"VIOLIN"**

*   **V** - **V**iolin string adhesions (Hallmark sign)
*   **I** - **I**nflammation of liver capsule (Glisson's)
*   **O** - **O**ften mistaken for Cholecystitis
*   **L** - **L**iver function tests are NORMAL (usually)
*   **I** - **I**nfection (Chlamydia/Gonorrhea)
*   **N** - **N**o parenchymal involvement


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
