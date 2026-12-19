---
status: pending
tags: []
subject: Gynaecology
topic: Urinary And Intestinal Tract In Gynaecology
up: 251
---
# Urethritis

### Definition
Urethritis is the inflammation of the [[urethra]]. In women, it is a common cause of lower urinary tract symptoms and is frequently associated with sexually transmitted infections (STIs) or non-infectious causes like hypoestrogenism.

### Etiology and Classification
Urethritis is broadly classified based on the causative agent:

**1. Infectious Urethritis**
*   **Gonococcal Urethritis:** Caused by *[[Neisseria gonorrhoeae]]*.
*   **Non-Gonococcal Urethritis (NGU):** Most commonly caused by *[[Chlamydia trachomatis]]*.
*   **Other Pathogens:**
    *   *Mycoplasma genitalium*
    *   *[[Trichomonas vaginalis]]*
    *   *[[Herpes Simplex Virus]]* (HSV) usually involves the vulva/vagina but can cause urethritis.

**2. Non-Infectious Urethritis**
*   **Atrophic Urethritis:** Occurs in postmenopausal women due to estrogen deficiency, leading to thinning of the urethral mucosa.
*   **Traumatic:** Caused by catheterization or sexual intercourse ("Honeymoon cystitis").
*   **Chemical:** Irritation from soaps, lotions, or spermicides.

### Clinical Features
Women with urethritis often present with symptoms indistinguishable from [[cystitis]].
*   **Dysuria:** Pain or burning sensation during urination.
    *   *Internal dysuria* (felt inside the body) typically suggests urethritis or cystitis.
    *   *External dysuria* (felt as urine passes over inflamed labia) suggests vulvovaginitis (e.g., Candidiasis, Trichomoniasis, Herpes).
*   **Frequency and Urgency:** Increased need to void.
*   **Urethral Discharge:** Purulent or mucopurulent discharge (more common in gonococcal infection).
*   **Pyuria:** Presence of white blood cells in urine.
*   **Hematuria:** Occasionally seen.

> **Note:** In women, symptoms of urethritis alone are rare; it often coexists with cervicitis (mucopurulent cervicitis) or vaginitis.

### Diagnostic Evaluation
A systematic approach is required to distinguish urethritis from cystitis and vaginitis.

| Investigation | Findings |
| :--- | :--- |
| **Urinalysis** | **Pyuria** (WBCs) without bacteriuria often suggests *Chlamydia*. Hematuria may be present. |
| **Urine Culture** | Used to rule out typical bacterial cystitis (e.g., *E. coli*). In Chlamydial urethritis, routine cultures are sterile (**Sterile Pyuria**). |
| **Urethral/Cervical Swab** | Swabs are taken for Gram stain and culture. |
| **NAAT** | **Nucleic Acid Amplification Test** is the gold standard for diagnosing *Chlamydia trachomatis* and *Neisseria gonorrhoeae*. |
| **Wet Mount** | To rule out *Trichomonas vaginalis* (motile protozoa) or *Candida* (yeast/hyphae) if vaginitis symptoms are present. |

**> [!warning] Diagram Alert
> Female Urethra Anatomy**
*(A diagram showing the female urethra's relation to the bladder, vagina, and pubic symphysis would be helpful here. It should highlight the short length of the female urethra, predisposing it to ascending infections.)*

### Urethral Syndrome
This condition describes women who present with symptoms of lower urinary tract infection (dysuria, frequency, urgency) but have **no proven infection** (sterile cultures) and no obvious bladder pathology.

*   **Prevalence:** Occurs in 20–30% of women.
*   **Symptoms:** Long duration of dysuria, frequency, urgency, and urethral pain.
*   **Pathology:** Chronically inflamed urethra.
*   **Etiology:**
    *   **Atrophy:** Postmenopausal estrogen deficiency.
    *   **Immunological/Allergic:** Reactions to irritants.
    *   **Psychogenic:** Anxiety or stress-related.
    *   **Stenosis:** Urethral stenosis or fibrosis (less common).
*   **Management:**
    *   **Urethral Dilatation:** To relieve stenosis or spasm.
    *   **Topical Estrogen**: For postmenopausal women to reverse atrophy.
    *   **Tricyclic Antidepressants:** Can help with chronic pain/urgency.
    *   **Behavioral Therapy:** Bladder training.

### Management of Infectious Urethritis
Treatment is usually empirical, covering both Gonorrhea and Chlamydia, while awaiting test results.

**1. Gonococcal Urethritis**
*   **Regimen:**
    *   **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]** 500 mg IM (single dose) **PLUS**
    *   **[[Azithromycin]]** 1 g Oral (single dose) OR **[[Doxycycline]]** 100 mg BD for 7 days.
*   *Note:* Dual therapy is recommended to cover potential co-infection with Chlamydia and to combat antimicrobial resistance.

**2. Non-Gonococcal Urethritis (Chlamydia)**
*   **Regimen:**
    *   **Azithromycin** 1 g Oral (single dose) **OR**
    *   **Doxycycline** 100 mg Oral BD for 7 days.
*   *Pregnancy:* Azithromycin is safe; Doxycycline is contraindicated. Erythromycin is an alternative.

**3. Trichomonas Urethritis**
*   **Regimen:** **[[Metronidazole]]** 2 g Oral (single dose) or 400-500 mg BD for 7 days. (Avoid alcohol during treatment).

**4. Atrophic Urethritis**
*   **Regimen:** Topical **Estrogen Cream** applied to the urethra and vestibule.

### General Advice and Follow-up
*   **Partner Notification:** Sexual partners must be treated to prevent reinfection (Ping-Pong infection).
*   **Abstinence:** Avoid sexual intercourse until treatment is completed (usually 7 days).
*   **Screening:** Screen for other STIs (Syphilis, HIV, Hepatitis B).
*   **Hygiene:** Proper perineal hygiene (front-to-back wiping) to prevent reinfection.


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
