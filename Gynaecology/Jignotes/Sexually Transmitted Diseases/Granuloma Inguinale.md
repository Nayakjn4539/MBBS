---
status: pending
tags: []
subject: Gynaecology
topic: Sexually Transmitted Diseases
up: 231
---
# Granuloma Inguinale

### Granuloma Inguinale (Donovanosis)

**Granuloma Inguinale**, also known as **Donovanosis**, is a chronic, progressive bacterial infection of the genital region. It is classified as a sexually transmitted disease (STD) but is relatively rare in developed countries, being more common in tropical and subtropical regions (e.g., India, Papua New Guinea, Caribbean, central Australia).

#### Etiology
*   **Causative Agent:** [[Granuloma Inguinale|Klebsiella granulomatis]] (formerly known as *Calymmatobacterium granulomatis*).
*   **Characteristics:** It is a Gram-negative, obligate intracellular bacterium.
*   **Transmission:** primarily through sexual contact; however, non-sexual transmission (fecal-oral or autoinoculation) has been suggested in some cases.

#### Pathogenesis and Incubation
*   **Incubation Period:** Highly variable, ranging from **1 week to 12 weeks** (average 17 days).
*   The bacteria infect mononuclear leukocytes and proliferate, leading to the formation of granulomatous tissue.

#### Clinical Features
The clinical presentation is characteristically chronic and indolent.

**1. The Lesion**
*   **Onset:** Begins as a small, painless papule or nodule that eventually ulcerates.
*   **Appearance:**
    *   **Beefy Red Ulcer:** The classic presentation is a large, expanse of beefy red, velvety granulation tissue.
    *   **Raised Edges:** The ulcer has rolled, raised margins.
    *   **Friable:** It bleeds easily on contact (touch).
    *   **Painless:** Unlike chancroid or herpes, the ulcer is typically painless (unless secondary infection occurs).

**2. Lymphatic Involvement**
*   **No True Lymphadenopathy:** The inguinal lymph nodes are usually *not* involved.
*   **Pseudobubo:** The disease spreads subcutaneously to the inguinal region, creating a swelling that mimics a lymph node (bubo). This is actually subcutaneous granulation tissue, not lymphadenitis.

> [!warning] Diagram Alert
> Clinical image showing a beefy red, exuberant ulcer in the inguinal region characteristic of Donovanosis

#### Variants of Lesions
1.  **Ulcerogranulomatous:** Most common; beefy red, bleeding ulcers.
2.  **Hypertrophic (Verrucous):** Dry, warty vegetative masses (can mimic [[Genital Warts|condylomata acuminata]]).
3.  **Necrotic:** Deep, foul-smelling ulcer resulting from tissue destruction.
4.  **Sclerotic (Cicatricial):** Extensive fibrosis and scarring, potentially leading to stenosis.

#### Diagnosis
Diagnosis is often clinical but requires confirmation to rule out other causes of genital ulcers (e.g., malignancy, syphilis).

**1. Microscopy (Diagnostic Standard)**
*   **Technique:** Crush preparation or biopsy from the edge of the ulcer.
*   **Staining:** Giemsa or Wright's stain.
*   **Finding:** Presence of **Donovan bodies**.
    *   These are intracellular inclusions within large mononuclear cells (macrophages/histiocytes).
    *   They appear as bipolar staining rods with a **"Safety Pin" appearance**.

> [!warning] Diagram Alert
> Microscopic view of a macrophage containing Donovan bodies showing the characteristic safety-pin appearance

**2. Biopsy**
*   Required if the diagnosis is uncertain or to rule out [[squamous cell carcinoma]], as chronic ulcers can undergo malignant transformation.

**3. Culture**
*   The organism is extremely difficult to culture and this is not used for routine diagnosis.

#### Differential Diagnosis of Genital Ulcers
A comparative analysis is crucial for exam purposes.

| Feature | [[Syphilis]] (Chancre) | [[Herpes Genitalis]] | [[Chancroid]] | Granuloma Inguinale |
| :--- | :--- | :--- | :--- | :--- |
| **Causative Organism** | *Treponema pallidum* | HSV-1 or HSV-2 | *Haemophilus ducreyi* | *Klebsiella granulomatis* |
| **Incubation** | 9–90 days (Avg 21) | 2–7 days | 3–10 days | 1–12 weeks |
| **Pain** | **Painless** | **Painful** | **Painful** | **Painless** |
| **Ulcer Appearance** | Single, hard/indurated base, clean floor | Multiple, shallow vesicles/ulcers, erythematous base | Soft, ragged undermined edges, purulent base | **Beefy red**, exuberant granulation tissue, bleeds on touch |
| **Lymphadenopathy** | Bilateral, firm, rubbery, painless | Bilateral, tender, soft | Unilateral, tender, suppurative (Bubo) | **Pseudobubo** (Subcutaneous granulation) |

#### Treatment
The goal is to cure the infection and prevent tissue destruction. Treatment must be prolonged compared to other STIs.

**First-Line Regimens:**
*   **[[Azithromycin]]:** 1 g orally once per week for at least 3 weeks or until all lesions have completely healed.
*   **[[Doxycycline]]:** 100 mg orally twice a day for at least 3 weeks or until all lesions have completely healed.

**Alternative Regimens:**
*   **[[Ciprofloxacin]]:** 750 mg orally twice a day.
*   **[[Erythromycin]] base:** 500 mg orally four times a day.
*   **Trimethoprim-sulfamethoxazole (Bactrim):** One double-strength tablet orally twice a day.

**Duration:**
*   Therapy must be continued until the lesions have completely re-epithelialized (healed). Relapse can occur 6–18 months after therapy.

#### Complications
If left untreated, Granuloma Inguinale can cause severe morbidity:
*   **Genital Mutilation:** Extensive destruction of genital tissue.
*   **Secondary Infection:** Superinfection by other bacteria.
*   **[[Elephantiasis]]:** Chronic inflammation and scarring can block lymphatic channels, leading to massive swelling of the external genitalia (pseudo-elephantiasis).
*   **Malignancy:** Chronic ulcers predispose to the development of Squamous Cell Carcinoma of the vulva or penis.
*   **Metastatic Infection:** Rare hematogenous spread to bones, joints, or liver.

### Mnemonics for Exam

**"Donovan is a BEEFY guy who uses a SAFETY PIN but feels NO PAIN"**
*   **Donovan:** [[Donovanosis]] (Granuloma Inguinale)
*   **BEEFY:** Beefy red, velvet-like ulcer.
*   **SAFETY PIN:** Appearance of Donovan bodies on microscopy.
*   **NO PAIN:** The ulcer is painless.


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
