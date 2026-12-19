---
status: pending
tags: []
subject: Gynaecology
topic: Urinary And Intestinal Tract In Gynaecology
up: 248
---

# Cystitis

**Cystitis** denotes the inflammation of the [[urinary bladder]]. It represents a lower urinary tract infection (UTI). It is a common gynecological and urological problem due to the anatomical proximity of the female genital and urinary tracts.

#### Etiology and Microbiology
Most cases are bacterial in origin.
*   **Most Common Pathogen:** **[[Escherichia coli]]** accounts for >80% of cases.
*   **Other Gram-Negative Organisms:** *[[Klebsiella]]*, *Proteus*, and *Enterobacter* species.
*   **Gram-Positive Organisms:** *Staphylococcus saprophyticus* (common in young sexually active women), *Enterococcus*.
*   **Hospital-Acquired:** *[[Pseudomonas Aeruginosa|Pseudomonas]]* is more common in nosocomial infections.

**Mnemonic for Organisms: KEEPS**
*   **K**lebsiella
*   **E**._coli_ (Most Common)
*   **E**nterococcus
*   **P**roteus / Pseudomonas
*   **S**taphylococcus saprophyticus

#### Predisposing Factors in Women
Women are more prone to UTIs than men due to:
*   **Short Urethra:** Anatomically close to the contaminated perineum and anal canal.
*   **Sexual Activity:** Mechanical trauma and introduction of bacteria ("Honeymoon cystitis").
*   **Menopause:** Estrogen deficiency leads to atrophic changes and higher vaginal pH, altering flora.
*   **Instrumentation:** Catheterization.
*   **Pregnancy:** Stasis of urine due to physiological changes.

#### Clinical Features
Patients typically present with irritative voiding symptoms. Systemic signs are usually absent.

| Symptom | Description |
| :--- | :--- |
| **Frequency** | Frequent voiding of small amounts of urine. |
| **Urgency** | Sudden, compelling desire to pass urine. |
| **Dysuria** | Painful or burning sensation during urination. |
| **Suprapubic pain** | Pain localized above the pubic bone. |
| **[[Hematuria]]** | Blood in the urine (gross or microscopic). |
| **Absence of Fever** | High fever usually indicates upper tract involvement ([[pyelonephritis]]). |

#### Diagnosis and Investigations

> [!warning] Diagram Alert
> Algorithm for the evaluation of a woman presenting with dysuria and frequency, differentiating between cystitis, vaginitis, and urethritis

**1. Urinalysis (Dipstick and Microscopy)**
*   **Microscopy:** Reveals **pyuria** (pus cells) and bacteriuria. Presence of WBCs >10/hpf is significant.
*   **Dipstick Test:**
    *   **Nitrite test:** Detects Enterobacteriaceae (which convert nitrate to nitrite). High specificity.
    *   **Leukocyte esterase:** Indicates presence of WBCs (pyuria).

**2. Urine Culture and Sensitivity**
*   **Indicated when:**
    *   Diagnosis is uncertain.
    *   Suspected pyelonephritis.
    *   Recurrent infections.
    *   Pregnancy.
    *   Symptoms persist after 48–72 hours of therapy.
*   **Significant Bacteriuria:** Colony count > $10^5$ CFU/mL of a single organism in a midstream clean-catch specimen.

**3. Imaging**
*   **[[Ultrasonography]]/CT:** Generally not required for uncomplicated cystitis. Indicated if obstruction, calculi, or abscess are suspected, or if fever persists despite treatment.

#### Differential Diagnosis
It is crucial to differentiate cystitis from other causes of dysuria.

*   **Vaginitis (Candida/Trichomonas):** Associated with external dysuria, vaginal discharge, and pruritus. Pyuria and hematuria are typically absent.
*   **[[Urethritis]]:** Caused by *Chlamydia* or *Gonorrhea*. Often associated with mucopurulent cervicitis.
*   **[[Interstitial Cystitis]] (Painful Bladder Syndrome):** Chronic condition with pain on bladder filling relieved by emptying; sterile urine cultures.

#### Management

**1. General Measures**
*   **Hydration:** Oral hydration to flush out bacteria.
*   **Perineal Hygiene:** Wiping front to back.

**2. Pharmacological Treatment (Uncomplicated Cystitis)**
Empirical therapy is often started based on urinalysis.

| Drug Class | Regimen | Notes |
| :--- | :--- | :--- |
| **[[Nitrofurantoin]]** | 100 mg BD orally for 5 days | Optimal choice; spares vaginal flora. |
| **Trimethoprim-sulfamethoxazole** (TMP-SMX) | 160/800 mg BD orally for 3 days | Effective where resistance <20%. |
| **[[Fluroquinolones\|Fluoroquinolones]]** | E.g., Levofloxacin | Reserved for complicated cases or resistance; high efficacy. |
| **Urinary Analgesics** | [[Phenazopyridine]] | Provides symptomatic relief for dysuria (turns urine orange). |

**3. Recurrent Cystitis**
Defined as $\ge$ 2 infections in 6 months or $\ge$ 3 in a year.
*   **Continuous Prophylaxis:** Low dose antibiotic daily.
*   **Postcoital Prophylaxis:** Single dose after intercourse.
*   **Patient-Initiated Therapy:** Patient starts short-course treatment at onset of symptoms.

#### Special Entities

**Interstitial Cystitis (Painful Bladder Syndrome)**
*   A chronic condition characterized by bladder pain and irritative voiding symptoms without infection.
*   **Symptoms:** Pain (suprapubic, pelvic) worse with bladder filling and relieved by emptying.
*   **Diagnosis:**
    *   **Cystoscopy with Hydrodistention:** May show **glomerulations** (petechial hemorrhages) or **Hunner's ulcers**.
    *   **Potassium Sensitivity Test:** Instillation of KCl causes pain (controversial utility).
*   **Treatment:** Dietary modification (avoid acid/caffeine), pentosan polysulfate sodium, intravesical therapies (DMSO, heparin), and nerve stimulation.

**Radiation Cystitis**
*   Chronic complication occurring in 1–5% of patients post-radiotherapy for cervical cancer.
*   Can lead to hematuria, urgency, and fistulas.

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
