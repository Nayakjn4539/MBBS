---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Intestine
up: 351
---
# Tests of Intestinal Functioning

Evaluation of intestinal functioning assesses the physiological capabilities of the gut, specifically **motility** (movement), **digestion**, **absorption**, and **excretion**. These tests distinguish between structural (anatomical) lesions and functional disorders like [[Irritable Bowel Syndrome]] (IBS) or Intestinal Failure.

### 1. Tests for Motility and Transit
These investigations assess the neuromuscular integrity of the gastrointestinal tract.

#### A. Oesophageal and Gastric Motility
While primarily upper GI, these affect downstream intestinal function.
*   **Oesophageal Manometry:** Measures the pressure and coordination of the Lower Oesophageal Sphincter (LOS) and esophageal body. Essential for diagnosing [[Achalasia Cardia]].
*   **24-hour pH monitoring:** The gold standard for [[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD). A probe measures acid exposure in the distal oesophagus.

#### B. Small and Large Bowel Transit
*   **Colonic Transit Studies:** Used to differentiate between slow-transit constipation (colonic inertia) and pelvic floor dysfunction.
    *   **Method:** The patient ingests radiopaque markers (shapes), and abdominal X-rays are taken at intervals (e.g., day 3 and day 5) to track their progression.
    *   **Interpretation:** Retention of markers scattered throughout the colon suggests Slow-transit constipation, whereas retention in the rectosigmoid suggests Obstructed defecation.
*   **SmartPill (Wireless Motility Capsule):** Measures pH, pressure, and temperature to calculate transit times through the stomach, small bowel, and colon.

#### C. Anorectal Function Tests
These are critical for evaluating Chronic Constipation, [[Faecal Incontinence]], and Hirschsprung's Disease.

| Test | Indication | Diagnostic Findings |
| :--- | :--- | :--- |
| **Anorectal Manometry** | Hirschsprung's Disease, Incontinence | **Absence of rectoanal inhibitory reflex (RAIR)** is diagnostic for Hirschsprung's. Assesses resting pressure (internal sphincter) and squeeze pressure (external sphincter). |
| **Defecating Proctography** | Obstructed defecation, [[Rectal Prolapse]] | Dynamic assessment of the anorectal angle and pelvic floor descent during evacuation. Identifies Rectocele or [[Intussusception]]. |
| **Balloon Expulsion Test** | Dyssynergic defecation | Inability to expel a water-filled balloon within a set time indicates pelvic floor incoordination. |

> [!warning] Diagram Alert
> Anorectal manometry tracing showing the absence of the rectoanal inhibitory reflex in Hirschsprung's disease

---

### 2. Tests for Digestion and Absorption (Exocrine Function)
Malabsorption syndromes and pancreatic insufficiency require biochemical analysis of stool and breath.

#### A. Stool Analysis
*   **Steatorrhoea Assessment:** Presence of excess neutral fat in the stool. Bulky, pale, offensive stools that float indicate fat malabsorption.
*   **Creatorrhoea Assessment:** Presence of undigested striated muscle fibers in the stool, indicative of [[Chronic Pancreatitis]] or rapid transit.
*   **Fecal Elastase-1**: The specific test for pancreatic exocrine insufficiency. Low levels (<200 µg/g) indicate pancreatic insufficiency as elastase is not degraded in the gut.
*   **Fecal Occult Blood Test (FOBT):** Detects hidden blood (microscopic haemoglobin) not visible to the naked eye. Used for screening colorectal cancer or investigating anaemia.

#### B. Pancreatic Function Tests
*   **Pancreolauryl Test:** A tubeless test where pancreatic esterase cleaves fluorescein dilaurate taken orally. Fluorescein is absorbed and quantified in urine after 2 days.
*   **[[Secretin Stimulation Test]]:** An invasive test where [[Secretin]] is injected to stimulate pancreatic secretion, which is then aspirated and analyzed for bicarbonate content.
*   **Lundh Test:** A test meal is given, and duodenal juices are aspirated to measure trypsin activity (largely historical).

#### C. Breath Tests
*   **Hydrogen Breath Test:** Used to diagnose Small Intestinal Bacterial Overgrowth (SIBO) and carbohydrate malabsorption (e.g., lactose intolerance). Bacteria ferment undigested sugars, producing hydrogen which is exhaled.
*   **Urea Breath Test (13C or 14C):** Detects *[[Helicobacter pylori]]* infection. The bacteria's urease enzyme splits labeled urea into ammonia and labeled CO2, which is detected in the breath.

---

### 3. Histological and Enzymatic Analysis
When functional testing suggests pathology, tissue diagnosis provides confirmation.

*   **Rectal Biopsy:**
    *   **Suction Rectal Biopsy:** Essential for Hirschsprung's disease.
    *   **Staining:** **Acetylcholinesterase staining** reveals hypertrophied nerve bundles and absence of ganglion cells.
*   **Small Bowel Biopsy:**
    *   Performed via endoscopy (D2/D3 segments).
    *   **Findings:** Villous atrophy and crypt hyperplasia in Coeliac Disease; trophozoites in [[Giardiasis]].
*   **Full-Thickness Biopsy:**
    *   Requires laparoscopy or mini-laparotomy.
    *   Used to diagnose primary Enteric Neuropathies or Visceral Myopathies in severe intestinal pseudo-obstruction.

---

### 4. Neuroendocrine Function Tests
Tumors of the neuroendocrine system (NETs) secrete hormones that alter intestinal function (motility and secretion).

*   **Urinary [[5-Hydroxyindoleacetic Acid|5-HIAA]] (5-hydroxyindoleacetic acid):** A metabolite of serotonin. Elevated in [[Stomach - Carcinoid Syndrome|Carcinoid Syndrome]] (associated with flushing and diarrhoea).
*   **Serum Chromogranin A:** A general tumor marker for neuroendocrine tumors.
*   **[[Gastrin]] Levels:** Elevated in [[Zollinger-Ellison Syndrome]] (Gastrinoma), causing recurrent peptic ulceration and diarrhoea.

---

### Mnemonic for Intestinal Failure Causes
**"SINS"** of the Gut:
*   **S**hort Bowel (Resection)
*   **I**nfections (SIBO, Whipple's)
*   **N**euromuscular (Hirschsprung's, Pseudo-obstruction)
*   **S**ecretory/Surface area loss (Coeliac, IBD)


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
