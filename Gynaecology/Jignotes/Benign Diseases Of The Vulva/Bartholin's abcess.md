---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 199
---

# Bartholin's abcess

# Bartholin's Abscess

### Anatomy and Physiology
The Bartholin's glands (also known as greater vestibular glands) are two small compound racemose glands located in the vulva.
*   **Location:** Situated in the superficial perineal pouch, bilaterally at the **5 o'clock and 7 o'clock positions**. They lie deep to the posterior ends of the labia minora and bulbospongiosus muscle.
*   **Duct:** The duct is approximately **2 cm long**. It opens into the vestibule outside the hymen at the junction of the anterior two-thirds and posterior one-third of the groove between the [[External Genitalia#Hymen|hymen]] and labium minora.
*   **Lining:** The gland and the duct are lined by **multilayered columnar epithelium**, .
*   **Function:** Secretion of abundant alkaline mucus during sexual excitement to provide lubrication.
*   **Palpability:** A normal Bartholin's gland is **not palpable**.

> [!warning] Diagram Alert
> Anatomy of the vulva showing the location of Bartholin glands at 5 and 7 o'clock positions relative to the introitus

---

### Etiiopathogenesis
The formation of an abscess usually follows a stepwise pathology:
1.  **Obstruction:** The narrow duct becomes obstructed due to infection, trauma, or thickened mucus.
2.  **Cyst Formation:** Retention of secretions leads to the dilation of the duct and gland, forming a Bartholin's cyst.
3.  **Infection:** The cyst becomes infected, converting the serous/mucoid content into pus, resulting in a [[Bartholin's abcess|Bartholin's abscess]].

**Microbiology:**
Infection is often polymicrobial (mixed flora). Common pathogens include:
*   **Aerobes:** *[[Escherichia coli]]* (common), *[[Staphylococcus aureus]]* (including MRSA), Group B Streptococcus.
*   **Anaerobes:** *[[Gram Negative Bacilli infections#Bacteroides species|Bacteroides species]]*.
*   **Sexually Transmitted Pathogens:** *[[Neisseria gonorrhoeae]]* and *[[Chlamydia trachomatis]]*.

---

### Clinical Features
Patients are typically women of reproductive age (under 30 years).
*   **Symptoms:**
    *   Acute, rapid onset of severe **vulvar pain** and swelling.
    *   Difficulty in walking or sitting ("discomfort on adduction of thighs").
    *   Dyspareunia.
    *   Low-grade fever (systemic symptoms are less common unless cellulitis is present).
*   **Signs:**
    *   **Unilateral swelling** in the posterior half of the labium majus.
    *   The overlying skin is **red, tense, shiny**, and edematous.
    *   **Tenderness** is marked; fluctuation may be present.
    *   **"S"-shaped Introitus:** The distension distorts the introitus, pushing it to the opposite side, creating a characteristic sigmoid or "S" shape.
    *   Palpable inguinal lymphadenopathy may be present.

> [!warning] Diagram Alert
> Clinical appearance of Bartholin's abscess showing unilateral swelling, redness, and distortion of the introitus into an S-shape

---

### Differential Diagnosis
*   **Benign Cysts:** [[Epidermal inclusion cyst]], Sebaceous cyst, Mucous cyst of vestibule.
*   **Hernia:** [[Inguinal Hernia]] descending into the labia.
*   **Hydrocele:** Hydrocele of the canal of Nuck.
*   **Malignancy:** Bartholin gland carcinoma (primary adenocarcinoma or squamous cell carcinoma).
    *   *Note:* Any solid mass or abscess in a woman **>40 years** warrants a biopsy to rule out malignancy.
*   **Others:** [[Lipoma]], Fibroma, Hematoma.

---

### Management
The goal is drainage of the infection and prevention of recurrence.

#### 1. Medical Management
*   **Antibiotics:** Not routinely required for healthy patients with a simple drained abscess. Indications for broad-spectrum antibiotics include:
    *   Associated **cellulitis**.
    *   Systemic signs of infection (fever).
    *   Recurrent abscesses.
    *   Immunocompromised status.
    *   Culture-positive cases (e.g., MRSA, Gonorrhea).
*   **Analgesics:** For pain relief.
*   **Sitz Baths:** Warm water baths to promote comfort and drainage.

#### 2. Surgical Management
Simple **incision and drainage (I&D)** alone is discouraged due to a high rate of recurrence because the incision heals and closes the duct again.

**A. Marsupialization (Preferred for Recurrence)**
This creates a permanent opening (neostoma) for drainage.
*   **Procedure:**
    1.  Patient in lithotomy position; bladder emptied.
    2.  Vertical incision (1.5–3 cm) made over the vestibule, just external to the hymenal ring (mucocutaneous junction).
    3.  Pus is drained; loculi broken.
    4.  The lining of the cyst wall is everted and sutured to the vaginal mucosa/skin of the introitus with interrupted synthetic absorbable sutures (3-0 or 4-0).
    5.  This keeps the cavity open to allow healing by secondary intention from the base upwards.

**B. Word Catheter**
*   A small incision is made, pus drained, and a balloon-tipped catheter (Word catheter) is inserted into the cavity.
*   The balloon is inflated with 2–3 mL of saline to keep it in place.
*   The catheter is left for **4–6 weeks** to allow a permanent epithelialized tract to form.

**C. Excision (Bartholinectomy)**
*   **Indications:** Recurrent abscesses or cysts despite marsupialization; suspicion of malignancy.
*   **Timing:** Ideally performed when the gland is **quiescent** (not actively infected) to minimize bleeding and tissue trauma.
*   **Complications:** Hemorrhage (from the highly vascular vestibular bulb), hematoma formation, scarring, and dyspareunia.

---

### Special Considerations
*   **Pregnancy:** Abscess can be drained or aspirated. Definitive excision is usually deferred due to increased vascularity and risk of bleeding.
*   **Post-menopausal:** Any Bartholin's gland enlargement is highly suspicious. **Biopsy** is mandatory to exclude Bartholin gland carcinoma.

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
