---
status: pending
tags: []
subject: Dermatology
topic: Sexually Transmitted Infections
up: 110
---

# Donovanosis

### Overview
Donovanosis, also known as [[Granuloma Inguinale]], is a chronic, progressively destructive sexually transmitted infection primarily affecting the genitalia and perianal region. It is characterized by painless, beefy-red, bleeding ulcers that can cause significant local tissue destruction if left untreated.

### Etiology and Pathogenesis
*   **Causative Organism:** Klebsiella granulomatis (formerly *Calymmatobacterium granulomatis*), a gram-negative, intracellular bacillus.
*   **Incubation Period:** Highly variable, ranging from 8 to 80 days (average is 2 to 3 weeks).
*   **Transmission:** Primarily sexually transmitted (vaginal or rectal intercourse), requiring direct inoculation through a break in the skin or mucosa. Conjugal infection occurs in 12–52% of partners. Autoinoculation can also spread the disease to adjacent areas.

### Clinical Features
*   **Primary Lesion:** Begins as an indurated nodule or papule that eventually erodes to produce hypertrophic, vegetative granulation tissue.
*   **Ulcer Characteristics:**
    *   **Painless** (asymptomatic).
    *   **Beefy-red floor** covered with clean, exuberant granulation tissue.
    *   **Bleeds readily** on touch or manipulation due to extreme vascularity.
    *   **Elevated, serpiginous edges**.
*   **Sites of Predilection:**
    *   **Males:** Prepuce, frenulum, glans penis, and coronal sulcus.
    *   **Females:** Labia minora, fourchette, vestibule, and cervix.
    *   Distribution: Genitalia (90%), inguinal region (10%), perianal region (5-10%), and distant extragenital sites (1-5%).
*   **Lymph Node Involvement (The "Pseudobubo"):**
    *   True lymphadenopathy is classically *absent*.
    *   Patients instead develop pseudobuboes, which are subcutaneous nodules in the inguinal region that may eventually ulcerate to form typical donovanosis ulcers.

> [!warning] Diagram Alert
> illustration showing a beefy red genital ulcer with elevated serpiginous edges alongside an intact inguinal pseudobubo

**Mnemonic to remember clinical features: "BEEFY"**
*   **B**eefy-red floor
*   **E**levated, serpiginous margins
*   **E**xtra-lymphatic (True lymph nodes not involved; pseudobuboes present)
*   **F**ragile (Bleeds easily on touch)
*   **Y**es to Donovan bodies

### Complications
*   Giant, deforming ulcers.
*   Mutilation and severe destruction of the genitalia.
*   Esthiomene (pseudoelephantiasis of the genitals due to blocked lymphatic channels from severe cicatrization).
*   Persisting sinus tracts and hypertrophic, depigmented scars.
*   Rarely, malignant transformation into [[squamous cell carcinoma]].
*   Hematogenous or lymphatic dissemination to the liver, bones, eyes, or [[spleen]].

### Investigations and Diagnosis
*   **Tissue Smear (Crushed Tissue Smear):**
    *   *Procedure:* A small piece of tissue is obtained from the clean granulation tissue of the ulcer base, crushed between two glass slides, and smeared.
    *   *Stains used:* Giemsa stain, Wright's stain, or Leishman's stain.
    *   *Pathognomonic Finding:* Presence of Donovan bodies inside large mononuclear cells known as Pund cells.
    *   Donovan bodies appear as 1–2 µm ovoid, intracellular inclusions. They display bipolar condensation of chromatin, giving them a classic **"closed safety pin"** or **"telephone handle"** appearance.
*   **Biopsy / Histopathology:**
    *   Indicated if tissue smears are repeatedly negative or to rule out malignancy.
    *   Shows pseudoepitheliomatous hyperplasia at the ulcer margins.
    *   Dense dermal infiltrate of plasma cells, histiocytes, and polymorphonuclear [[Functions of Blood|leukocytes]] forming microabscesses.
    *   Toluidine blue staining of semithin plastic-embedded sections is considered the best method to visualize Donovan bodies in histology.

> [!warning] Diagram Alert
> microscopic view of a pund cell containing intracellular donovan bodies with classic safety pin appearance

### Differential Diagnosis
It is crucial to differentiate Donovanosis from other causes of genital ulcer disease. Note that mixed infections frequently occur, so a [[Syphilis|VDRL test]] or dark-ground microscopy for Syphilis, and HIV screening must always be performed.

| Feature | Donovanosis | [[Syphilis\|Primary Syphilis]] | [[Chancroid]] |
| :--- | :--- | :--- | :--- |
| **Causative Agent** | *Klebsiella granulomatis* | *[[Treponema pallidum]]* | *[[Haemophilus ducreyi]]* |
| **Pain** | Painless | Painless | Very painful |
| **Number of Ulcers** | Single or few | Usually single | Usually multiple |
| **Ulcer Base** | Firm | Button-like induration | Soft |
| **Ulcer Floor** | Beefy-red, bleeds easily | Clean, exudes serum on pressure | Dirty, purulent exudate |
| **Ulcer Margin** | Elevated and serpiginous | Regular, well-defined | Undermined, ragged |
| **Lymph Nodes** | No lymphadenopathy (pseudobubo) | Shotty, rubbery, bilateral | Unilateral, tender, suppurative (bubo) |

### Treatment
Therapy should be continued until the ulcer is completely healed (typically requiring a minimum of 3 weeks to prevent relapse).

*   **First-line Regimens:**
    *   [[Azithromycin]]: 1 g orally once a week for 3 weeks (or 500 mg daily for 3 weeks).
*   **Alternative Regimens:**
    *   [[Doxycycline]]: 100 mg orally twice daily (or 200 mg daily) for 3 weeks.
    *   Erythromycin base: 500 mg orally four times a day (2 g daily) for 3 weeks.
*   **Syndromic Management (Resource-poor settings):**
    *   Managed under the protocol for non-herpetic genital ulcers.
    *   Patients are often treated presumptively for both Syphilis and Chancroid (e.g., with single-dose Azithromycin 1 g and Intramuscular Benzathine penicillin), and further assessed for Donovanosis if the ulcer presents with typical beefy-red features and lacks true lymphadenopathy.
*   **General Measures:** Ensure partner evaluation and treatment. Follow-up is crucial to monitor complete healing and to watch for cicatrization and pseudoelephantiasis.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
