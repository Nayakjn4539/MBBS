---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 82
---

# Steps in Collection of Genital Tract Specimens

### Specimen Collection from the Genital Tract

The accurate laboratory diagnosis of sexually transmitted infections (STIs) and other genital tract diseases depends heavily on proper specimen collection, appropriate swab selection, and immediate transport.

> [!warning] Diagram Alert
> Flowchart detailing the selection of genital tract specimens based on clinical presentation (e.g., Urethral Discharge vs. Vaginal Discharge vs. Genital Ulcer)

#### 1. Selection of Swabs
The material of the swab is critical for the survival of fastidious organisms like [[Neisseria gonorrhoeae]].
*   **Recommended Swabs:** Dacron swabs or Rayon swabs are the preferred materials.
*   **Contraindicated Swabs:** Cotton swabs and calcium alginate swabs must be avoided because they contain fatty acids and other substances that are highly inhibitory to gonococci.

> **Mnemonic for Swab Selection in Genital Cultures:**
> **DR. CA**res!
> **D**acron & **R**ayon = Recommended!
> **C**otton & **A**lginate = Avoid!

#### 2. Specimen Collection in Males
**Acute Urethritis (e.g., Gonorrhea, Chlamydia)**
*   The urethral meatus is first cleaned with gauze soaked in normal saline.
*   The purulent discharge is expressed out by gently pressing at the base of the penis.
*   The expressed urethral exudate is collected directly onto glass slides for [[Staining techniques - Gram staining#Gram Staining|Gram staining]] or onto sterile Dacron swabs/Rayon swabs for culture.

**Chronic Urethritis**
*   Because urethral discharge is minimal in chronic cases, a prostatic massage is performed to collect the prostatic secretion.
*   Alternatively, the patient can be instructed to express and collect the morning drop of secretion before the first morning void.

#### 3. Specimen Collection in Females
*   **Cervical Swab:** This is the preferred specimen for diagnosing [[gonococcal urethritis]] and chlamydial cervicitis in women. The swab is carefully inserted into the endocervical canal and rotated to collect endocervical secretions.
*   **Vaginal Swab:** High vaginal swabs are generally *not* satisfactory for the isolation of Neisseria gonorrhoeae. However, they are useful for diagnosing [[bacterial vaginosis]] (involving [[Gardnerella vaginalis]] and Mobiluncus), vaginal candidiasis ([[Candida albicans]]), and [[trichomoniasis]] ([[Trichomonas vaginalis]]). 
*   **Urethral Swab:** May be collected in addition to the cervical swab if [[urethritis]] is clinically evident.

#### 4. Specimen Collection for Genital Ulcers
Extreme care and [[standard precautions]] must be taken as these lesions are highly infectious.

*   **Syphilis ([[Treponema pallidum]]):** 
    *   Clean the lesion with normal saline.
    *   Gently scrape the edge of the chancre or condylomata lata to express serous exudate (avoid gross bleeding). 
    *   The exudate is collected directly onto a coverslip or slide for dark ground microscopy.
*   **Donovanosis ([[Granuloma Inguinale|Klebsiella granulomatis]]):** 
    *   Clean the beefy red ulcer with a dry swab to remove surface debris.
    *   Roll a swab firmly over the ulcer edge, or crush a piece of granulation tissue between two slides to visualize Donovan bodies via Giemsa stain.
*   **Chancroid ([[Haemophilus ducreyi]]):** Collect a swab from the purulent base of the painful ulcer.
*   **Genital Herpes ([[Herpes simplex virus]]):** Collect vesicle fluid via needle aspiration or a sterile swab from the base of an unroofed vesicle for a [[Tzanck smear]] or viral culture.

#### 5. Urine Specimens
*   **First-Catch Urine:** The first portion of urine passed in the morning is the preferred specimen for the diagnosis of chlamydial urethritis and [[gonorrhea]] via nucleic acid amplification tests (NAATs). It contains the greatest amount of flushed urethral secretions.
*   **Mid-Stream Urine:** Specifically used for diagnosing [[cystitis]] and [[pyelonephritis]] (e.g., [[Escherichia coli]] infections), *not* for primary STI screening.

#### 6. Transport of Genital Specimens
*   Specimens for Neisseria gonorrhoeae must be plated immediately as the organism is extremely fragile and susceptible to drying and temperature changes.
*   If immediate plating is not possible, transport the swab in charcoal-coated swabs kept in Stuart's transport medium or Amies medium. 
*   Commercial transport systems like the JEMBEC system or Gono-Pak system containing selective media (e.g., modified Thayer-Martin medium) can also be used directly at the bedside.

### Summary of Preferred Specimens for Common Genital Pathogens

| **Clinical Syndrome** | **Causative Agent** | **Preferred Specimen** |
| :--- | :--- | :--- |
| **Purulent Urethritis** | Neisseria gonorrhoeae | Urethral swab (males), Cervical swab (females) |
| **Nongonococcal Urethritis (NGU)** | [[Chlamydia trachomatis]] | First-catch urine or Endocervical swab / Urethral swab |
| **Primary Syphilis** | Treponema pallidum | Serous exudate from hard chancre |
| **Chancroid** | Haemophilus ducreyi | Swab from ulcer base |
| **Donovanosis** | Klebsiella granulomatis | Tissue scraping or granulation tissue crush preparation |
| **Bacterial Vaginosis** | Gardnerella vaginalis | Vaginal discharge swab |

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
