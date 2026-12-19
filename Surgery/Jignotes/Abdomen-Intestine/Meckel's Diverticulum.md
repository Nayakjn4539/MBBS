---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Intestine
up: 361
---
# Meckel's Diverticulum

It is the most common congenital malformation of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], occurring in approximately 2% of the population. It represents a persistent remnant of the proximal part of the vitello-intestinal duct (omphalomesenteric duct).

### Embryology and Anatomy
The vitello-intestinal duct normally connects the primitive gut to the yolk sac and obliterates by the 5th to 7th week of gestation. Failure of this closure results in various anomalies, of which Meckel's Diverticulum is the most common.

**Anatomical Features:**
*   **Type:** It is a **true diverticulum**, meaning it possesses all three coats of the bowel wall (mucosa, submucosa, and muscularis propria).
*   **Location:** It arises from the **antimesenteric border** of the ileum.
*   **Blood Supply:** It has an independent blood supply from a branch of the superior mesenteric artery (the persistent vitelline artery), which runs in its own mesentery (mesodiverticulum).

> [!warning] Diagram Alert
> Drawing of the distal ileum showing Meckel's diverticulum on the antimesenteric border with its separate mesentery and blood supply

### The "Rule of 2"
This condition is classic for the "Rule of 2," a high-yield mnemonic for exams:
*   Occurs in **2%** of the population.
*   Located **2 feet** (60 cm) proximal to the ileocaecal valve.
*   Approximately **2 inches** (5 cm) long.
*   **2 times** more common in males than females.
*   Symptoms often present before the age of **2 years**.
*   Contains **2 types** of common heterotopic tissue:
    1.  **Gastric mucosa** (Most common, >50%).
    2.  **Pancreatic tissue**.
    *(Colonic mucosa and endometriosis can also occur rare).*

### Clinical Presentations
The majority of cases are asymptomatic and found incidentally during laparotomy or imaging. However, when symptomatic, it can mimic other acute abdominal conditions.

#### 1. Haemorrhage (Painless Rectal Bleeding)
*   Most common presentation in children.
*   **Mechanism:** Ectopic gastric mucosa secretes acid, causing peptic ulceration of the adjacent unprotected ileal mucosa (not the diverticulum itself).
*   **Sign:** Passage of maroon-colored stools (brick red) or [[melaena]]. It is usually painless and can be massive.

#### 2. Intestinal Obstruction
This is the most common presentation in adults. Mechanisms include:
*   **Band adhesion:** A fibrous band connecting the diverticulum to the umbilicus causing a volvulus of small bowel around it.
*   **[[Intussusception]]:** The diverticulum acts as a pathological lead point (ileo-ileal or ileo-colic).
*   **Internal Herniation:** Through a mesodiverticular band.
*   **Littre's Hernia:** Incarceration of the diverticulum within a hernia sac (inguinal or femoral).

#### 3. Diverticulitis (Meckel's Diverticulitis)
*   Mimics **[[acute appendicitis]]**.
*   Pain typically starts periumbilical (midgut origin) but may localize to the right iliac fossa or hypogastrium.
*   If perforation occurs, it may mimic a perforated duodenal ulcer or appendicular perforation.

#### 4. Umbilical Anomalies
If the duct remains patent or partially patent, it may present as:
*   **Umbilical fistula:** Fecal discharge from the umbilicus.
*   **Umbilical sinus:** Purulent discharge.
*   **Umbilical adenoma (Raspberry tumor):** Prolapsed mucosa at the umbilicus.

#### 5. Tumors
Rarely, tumors can arise within the diverticulum.
*   Benign: [[Lipoma]], [[Leiomyoma]].
*   Malignant: Carcinoid tumor (Neuroendocrine tumor), [[Gastrointestinal Stromal Tumours|GIST]], [[Adenocarcinoma]].

### Diagnosis and Investigations

| Investigation | Utility |
| :--- | :--- |
| **Technetium-99m pertechnetate scan** (Meckel's Scan) | **Investigation of Choice** for bleeding. The isotope is taken up by ectopic gastric parietal cells. Accuracy is 90-95%. |
| **Laparoscopy** | Definitive diagnosis for obstruction or equivocal pain. |
| **[[Computed Tomographyscan\|CT Scan]]** | May show an inflamed blind-ending pouch, but often difficult to distinguish from bowel loops. |
| **Enteroclysis** | Small bowel enema can sometimes demonstrate the diverticulum. |
| **Angiography** | Can detect the site of bleeding (anomalous vitelline artery) during acute hemorrhage. |

**Mnemonics for Meckel's Scan Sensitivity:**
The "scan" detects the **P**s:
*   **P**arietal cells (Gastric mucosa)
*   **P**erfusion (Must be bleeding or vascular)

### Management

#### 1. Symptomatic Meckel's Diverticulum
**Surgical Resection** is the treatment of choice.
*   **Approach:** Open or Laparoscopic resection.
*   **Technique:**
    *   **Wedge Resection (Meckelian Diverticulectomy):** The base is clamped obliquely and excised.
    *   **Segmental Resection:** Resection of the ileal segment containing the diverticulum followed by end-to-end anastomosis. This is preferred if:
        *   There is bleeding (ensures the ulcer in the adjacent ileum is removed).
        *   The base is wide or indurated.
        *   Tumor is present.

**Critical Surgical Alert:**
Do **NOT** simply clamp and ligate the base like an appendectomy. This can lead to:
1.  Stricture of the ileum (narrowing).
2.  Leaving behind ectopic mucosa (risk of recurrence).

#### 2. Incidental Finding (Asymptomatic)
Management is controversial when found during laparotomy for other conditions (e.g., appendectomy).
*   **Resect if:**
    *   Narrow neck/mouth (prone to obstruction).
    *   Thickened wall (palpable heterotopic tissue).
    *   Patient is a child (higher lifetime risk of complications).
    *   Attached fibrous bands are present.
*   **Leave alone if:**
    *   Wide-mouthed.
    *   Thin-walled (no palpable ectopic tissue).
    *   Patient is an adult/elderly (complication risk decreases with age).

> [!warning] Diagram Alert
> Drawing of surgical techniques showing Wedge Resection vs Segmental Resection of ileum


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
