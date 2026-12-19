---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1009
---


# Seminal Fluid (Semen)

Semen is a white, opalescent, thick, and mucoid fluid ejaculated during the male orgasm. It consists of spermatozoa suspended in the liquid secretions (seminal plasma) produced by the male accessory sex glands. It provides a nutritive and protective medium for the survival and motility of sperm within the acidic environment of the female genital tract.

## General Physical Characteristics

| Parameter | Normal Value/Characteristic |
| :--- | :--- |
| **Volume** | 2.5 to 5.0 mL per ejaculate |
| **Color** | White, opalescent (yellowish tinge due to flavins) |
| **Specific Gravity** | 1.028 |
| **pH** | 7.35 to 7.50 (Alkaline) |
| **Normal Sperm Count** | 80 to 120 million sperm/mL |
| **Motility** | > 60% of sperm should be actively motile within 3 hours |
| **Morphology** | > 80% of sperm should have normal morphological structure |
| **Liquefaction Time** | Should liquefy within 10 to 30 minutes post-ejaculation |

> [!warning] Diagram Alert
> A pie chart illustrating the percentage volume contributions of the various male accessory glands to the total seminal fluid

## Composition and Sources of Seminal Fluid

The total volume of semen is a composite mixture derived from several sources within the male reproductive system.

### 1. Seminal Vesicles (Contributes ~60% of total volume)
The [[seminal vesicles]] secrete a viscous, yellowish fluid that forms the bulk of the seminal volume. This fluid is ejaculated last and helps wash the sperm through the ejaculatory duct and [[urethra]].
*   **[[Fructose]] (1.5 - 6.5 mg/mL):** The primary energy source for spermatozoa to maintain motility. 
*   **[[Prostaglandins]]:** React with cervical mucus to make it more receptive to sperm and cause reverse peristaltic contractions in the [[uterus]] and [[fallopian tubes]] to aid sperm transport.
*   **[[Fibrinogen]]:** Causes the semen to form a temporary coagulum immediately after ejaculation, keeping the sperm localized deep in the [[vagina]] near the cervix.
*   **Other components:** Ascorbic acid (Vitamin C), citric acid, [[amino acids]], flavins, and phosphorylcholine.

### 2. Prostate Gland (Contributes ~20 - 30% of total volume)
The [[prostate gland]] contributes a thin, milky, and slightly alkaline fluid that neutralizes the acidic vaginal secretions (pH 3.5-4.0) and the acidic metabolic end-products of the sperm, optimizing sperm motility.
*   **Fibrinolysin & Fibrinogenase:** Proteolytic enzymes that break down the seminal coagulum (liquefaction) 10 to 30 minutes after ejaculation, allowing sperm to become highly motile.
*   **Prostate-specific antigen (PSA):** A serine protease that facilitates sperm motility and liquefies coagulated semen.
*   **Other components:** [[Acid phosphatase]], zinc, [[spermine]] (helps in cell growth and differentiation), citric acid, [[cholesterol]], and [[phospholipids]].

### 3. Testes and Vas Deferens (Contributes ~10% of total volume)
*   Provides the actual spermatozoa (~100 million/mL) and a small amount of fluid from the seminiferous tubules and the epididymis. 

### 4. Bulbourethral Glands / Cowper's Glands (Contributes < 5% of total volume)
*   Small, pea-sized glands located near the base of the penis.
*   Secrete a clear, mucoid, and alkaline fluid prior to ejaculation that lubricates the urethra and neutralizes any residual acidic urine.

> **Mnemonic for Seminal Vesicle Secretions:**
> **F**ast **P**rogressive **S**wimmers **A**re **F**luid
> **F**ructose, **P**rostaglandins, **S**emenogelins (Fibrinogen), **A**scorbic acid, **F**lavins

## Applied Physiology: Semen Analysis (Seminogram)

[[Semen analysis]] is a routine and critical laboratory investigation. 
*   **Indications:** Evaluates male infertility, serves as a medico-legal tool in rape investigations, and confirms the effectiveness of a [[vasectomy]].
*   **Oligospermia:** Sperm count less than 20 million/mL. It is a major cause of male sterility.
*   **Azoospermia:** Complete absence of sperm in the ejaculate.
*   **Delayed Liquefaction:** If semen takes > 2 hours to liquefy, it suggests [[inflammation]] of the accessory glands or prostatic enzyme defects (e.g., lack of fibrinolysin).
*   **Absence of Fructose:** A pH < 7.0 coupled with absent fructose strongly indicates a congenital absence of the seminal vesicles or bilateral obstruction of the ejaculatory ducts.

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
