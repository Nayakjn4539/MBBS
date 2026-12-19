---
status: pending
tags: []
subject: Gynaecology
topic: Sexually Transmitted Diseases
up: 233
---

# Chancroid (Soft Chancre)

### Definition and Etiology
**Chancroid** is an acute, sexually transmitted ulcerative infection caused by the bacterium **[[Haemophilus ducreyi]]**. It is characterized by painful genital ulcers and painful inguinal lymphadenopathy.

*   **Causative Agent:** *Haemophilus ducreyi*, a small, Gram-negative, facultative anaerobic bacillus.
*   **Incubation Period:** Short, typically **3 to 7 days** (range 1–14 days).
*   **Transmission:** Highly contagious; sexually transmitted. It is a significant cofactor for the transmission of **[[HIV  AIDS|HIV]]** infection.

---

### Clinical Features
The hallmark of chancroid is the **painful** genital ulcer, often referred to as a "soft sore" or "soft chancre" to distinguish it from the hard, painless chancre of **[[Syphilis]]**.

#### 1. The Genital Ulcer
*   **Onset:** Begins as a tender papule that rapidly becomes a pustule and erodes to form an ulcer.
*   **Pain:** The lesions are characteristically **extremely painful** and tender.
*   **Number:** Often multiple (due to autoinoculation), though can be single.
*   **Appearance:**
    *   **Edges:** Irregular, ragged, and **undermined**.
    *   **Base:** Covered with a necrotic, purulent yellow-grey exudate.
    *   **Induration:** The base is soft (non-indurated), unlike the hard button-like base of a syphilitic chancre.
    *   **Bleeding:** The base is friable and **bleeds easily** on touch.
*   **Surrounding Tissue:** Often surrounded by an inflammatory red halo.

> [!warning] Diagram Alert
> detailed drawing of a chancroid ulcer showing undermined edges, purulent base, and surrounding erythema compared to a syphilitic chancre

#### 2. Inguinal Lymphadenopathy (Bubo)
*   Occurs in approximately 50% of patients.
*   **Characteristics:** Unilateral or bilateral, **painful**, and tender enlargement of inguinal lymph nodes.
*   **Progression:** The nodes may become fluctuant and suppurate, forming a **Bubo**. If untreated, the bubo may rupture, forming a large draining sinus or ulcer.

---

### Differential Diagnosis of Genital Ulcers
A clinical diagnosis based solely on history and examination is often inaccurate. It is crucial to differentiate Chancroid from **[[Herpes simplex virus]]** (HSV) and **[[Treponema pallidum]]** (Syphilis).

| Feature | **Chancroid** | **Syphilis (Primary)** | **Herpes Genitalis** |
| :--- | :--- | :--- | :--- |
| **Causative Agent** | *Haemophilus ducreyi* | *Treponema pallidum* | *Herpes simplex virus* |
| **Incubation** | 1–14 days (short) | 9–90 days (long) | 2–7 days |
| **Pain** | **Very Painful** | **Painless** (unless superinfected) | **Painful** |
| **Lesion Count** | Often multiple | Usually single | Multiple vesicles/ulcers |
| **Appearance** | Deep, undermined edges, purulent base, soft | Clean, hard base, indurated, raised margins | Superficial, erythematous base, grouped vesicles |
| **Lymphadenopathy**| **Painful**, suppurative (Bubo) | **Painless**, firm, rubbery, non-suppurative | **Painful**, tender, soft |
| **Induration** | Soft (Soft Chancre) | Hard (Hard Chancre) | None |

*[Sources: 499, 1325, 1607]*

---

### Diagnosis
Definitive diagnosis requires the identification of *H. ducreyi*. However, because the organism is fastidious and difficult to culture, diagnosis is often made clinically after excluding Syphilis and HSV.

1.  **Microscopy (Gram Stain):**
    *   Samples taken from the base of the ulcer or bubo aspirate.
    *   **Appearance:** Gram-negative coccobacilli arranged in parallel chains described as a **"School of Fish"** or **"Railroad Track"** appearance.
    *   *Note:* Sensitivity is poor; not reliable for ruling out disease.

2.  **Culture:**
    *   Definitive method but difficult.
    *   Requires selective media (e.g., Mueller-Hinton agar with hemoglobin and serum).

3.  **Molecular Tests:**
    *   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)** is sensitive but may not be widely available in resource-poor settings where the disease is most common.

4.  **Syndromic Approach:**
    *   In settings without laboratory support, patients with genital ulcers are often treated syndromically for both Syphilis and Chancroid.

---

### Management and Treatment
Treatment aims to cure the infection, resolve clinical symptoms, and prevent transmission.

#### 1. Medical Management
Current guidelines (CDC/WHO) recommend the following regimens:

*   **First-line Therapies:**
    *   **[[Azithromycin]]**: 1 g orally in a single dose.
    *   **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]**: 250 mg intramuscularly (IM) in a single dose.

*   **Alternative Therapies:**
    *   **[[Ciprofloxacin]]**: 500 mg orally twice a day for 3 days (Contraindicated in pregnancy).
    *   **[[Erythromycin]]** base: 500 mg orally four times a day for 7 days.

#### 2. Management of Sexual Partners
*   Partners should be examined and treated if they had sexual contact with the patient within the **10 days** preceding the onset of symptoms.

#### 3. Follow-up
*   Patients should be re-examined 3–7 days after treatment initiation.
*   Ulcers usually improve symptomatically within 3 days and objectively within 7 days. Large ulcers may take >2 weeks to heal.
*   **HIV Testing:** All patients with genital ulcers should be screened for **HIV** and **Syphilis** at the time of diagnosis and potentially re-tested 3 months later if initial tests are negative.

#### 4. Surgical Management
*   **Buboes:** Fluctuant lymph nodes (buboes) should typically be **aspirated** through healthy skin to prevent rupture and sinus formation. Incision and drainage (I&D) is generally avoided to prevent delayed healing.

---

### Mnemonics for Exam

**"You 'do cry' with *ducreyi*"**
*   *Haemophilus ducreyi* causes **painful** ulcers (you cry from pain).

**"Chancroid: It's PAIN"**
*   **P** - Painful ulcer
*   **A** - Adenopathy (Painful Bubo)
*   **I** - Incubation Short (3-7 days)
*   **N** - Negative for Syphilis/Herpes (Diagnosis of exclusion)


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
