---
status: pending
tags: []
subject: Gynaecology
topic: Ovulatioon And Menstruation Physiology
up: 26
Date: 2026-10-29
Time: 23:19
video link:
---
# Leptin
### Leptin in Reproductive Physiology
Leptin is a peptide hormone primarily secreted by adipose tissue (specifically white adipocytes). While classically known for regulating energy balance and satiety (the "satiety hormone"), it plays a critical permissive role in the function of the hypothalamic-pituitary-gonadal axis (HPG axis). It acts as a metabolic gatekeeper, informing the brain whether sufficient energy stores (body fat) are available to support reproduction.
#### Physiology and Mechanism of Action
*   **Source:** Produced by adipocytes; serum levels correlate directly with total body fat mass.
*   **Target:** Receptors in the Adrenal Gland (specifically the arcuate nucleus).
*   **Action on GnRH:**
    *   Leptin stimulates the release of [[Gonadotropin-Releasing Hormone]] (GnRH) from the hypothalamus.
    *   It is required for the generation of **GnRH pulses**.
    *   Adequate pulsatile GnRH is necessary to stimulate the pituitary to secrete [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH) and [[Follicle-Stimulating Hormone]] (FSH), which drive [[ovulation]] and [[menstruation]].

> [!warning] Diagram Alert
> Flowchart showing Adipose Tissue -> Leptin -> Hypothalamus (+) -> GnRH pulses -> Pituitary -> LH/FSH -> Ovaries -> Ovulation. Show a side branch indicating "Low Energy/Starvation" -> Low Leptin -> HPO Axis Shutdown

#### Role in Menstrual Disorders
The clinical significance of leptin is most evident when its levels are deranged (either too low or too high), disrupting the menstrual cycle.
**1. Hypoleptinemia (Low Leptin Levels)**
This is the primary mechanism behind **Functional Hypothalamic Amenorrhea (FHA)**.
*   **Conditions:** [[Anorexia nervosa]], bulimia, excessive exercise (runners, ballet dancers), and severe stress.
*   **Pathophysiology:**
    *   Severe weight loss or low body fat percentage leads to critically low circulating leptin.
    *   The hypothalamus senses a state of "starvation" or negative energy balance.
    *   **Result:** Decrease in the frequency of GnRH pulses.
    *   Reduced GnRH leads to low Luteinizing Hormone and [[Follicle-Stimulating Hormone\|FSH]] secretion.
    *   The ovaries are not stimulated, resulting in anovulation and [[amenorrhea]] (absence of menses).
    *   *Note:* It was previously suggested that a minimum of 17% body fat is needed for menarche and 22% for maintenance of menses; however, low energy availability (low leptin) is now considered the key driver rather than body fat percentage alone.

**2. Hyperleptinemia and Leptin Resistance**
This is often seen in conditions of excess energy storage.
*   **Conditions:** [[Obesity]], [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (PCOS).
*   **Pathophysiology:**
    *   Obese individuals have high levels of circulating leptin due to increased adipose mass.
    *   However, the HPO axis does not become hyperactive; instead, a state of **leptin resistance** may develop.
    *   In Polycystic Ovarian Syndrome, elevated leptin levels may act directly on the ovary to inhibit folliculogenesis, contributing to anovulation, although the primary driver in PCOS is often [[Metabolic Syndrome|insulin resistance]] and hyperandrogenism.

#### Leptin in Pregnancy
*   Leptin levels rise significantly during pregnancy.
*   It is synthesized by the placenta in addition to maternal adipose tissue.
*   It plays a role in fetal development and metabolic programming.

#### Clinical Application: Mnemonics
*   **"L**eptin **L**ets **L**abour **L**ast" (Not strictly true for labor, but helps remember it's permissive for reproduction).
*   **Better Mnemonic for Amenorrhea:** **L**ow **L**ipids = **L**ow **L**eptin = **L**ow **L**H = **L**oss of Menses.

#### Summary Table: Leptin Status and Menstrual Function

| Clinical State | Leptin Levels | GnRH Pulsatility | Menstrual Outcome |
| :--- | :--- | :--- | :--- |
| **Normal Weight** | Normal | Normal (Pulsatile) | Regular Ovulatory Cycles |
| **Athlete/Anorexia** | **Low** | **Decreased/Absent** | Hypothalamic Amenorrhea |
| **Obesity/PCOS** | **High** (Resistance) | Variable/Disordered | [[Oligomenorrhea]] / Anovulation |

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
