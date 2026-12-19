---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 529
---

### Freckles and Lentigines

Both freckles (also known as ephelides) and lentigines are dermatological conditions characterized by the presence of discrete hyperpigmented macules on the skin. While they may look similar initially, they possess distinct clinical features, anatomical distributions, and physiological responses to environmental factors.

#### Freckles (Ephelides)
*   **Patient Profile:** Most frequently observed in red-haired children and individuals with very fair skin.
*   **Distribution:** Confined primarily to light-exposed parts of the body. Common sites include the face, the V of the neck, and the dorsolateral aspect of forearms. They are characteristically and conspicuously absent on covered skin.
*   **Morphology:** Present as discrete, light brown, and ill-defined macules.
*   **Color Variegation:** They typically exhibit variegation in color and have a hallmark characteristic of darkening upon sun exposure.

#### Lentigines
*   **Patient Profile:** Do not show any specific predilection for fair skin or red hair.
*   **Distribution:** Can appear on any part of the body, lacking the strict sun-exposed predilection seen in freckles. Notably, they can also involve the mucosae.
*   **Morphology:** Present as discrete, dark brown, and sharply defined macules.
*   **Color Variegation:** Unlike freckles, lentigines do *not* darken upon sun exposure.
*   **Syndromic Associations:** Lentigines or specific anatomical freckling can act as a cutaneous marker for various multisystem syndromes:
    *   **[[Peutz-Jeghers syndrome]]:** Characterized by lentigines specifically located on the mucosal surface of lips.
    *   **[[Neurofibromatosis type 1]] (NF1):** Associated with axillary freckling and inguinal freckling alongside café-au-lait patches.
    *   **Naevus spilus:** Also known as a speckled lentiginous naevus, presenting as a localized proliferation of melanocytes.

#### Differences between Freckles and Lentigines

| Feature | Freckles | Lentigines |
| :--- | :--- | :--- |
| **Color** | Lighter (light brown), variegated | Darker (dark brown) |
| **Borders** | Ill-defined (less delineated edges) | Sharply defined |
| **Effect of Sun Exposure** | Darken significantly | Do not darken |
| **Typical Locations** | Exclusively sun-exposed areas (face, forearms, V of neck) | Anywhere on the body, including mucosal surfaces |
| **Associated Phenotype / Syndromes** | Fair skin, red hair | Peutz-Jeghers syndrome |

*Mnemonic to remember the key features of Freckles:*
**F** - **F**air skin/red hair predilection
**R** - **R**eacts to sun (darkens)
**E** - **E**xposed areas only (face, V of neck, forearms)
**C** - **C**olors vary (variegation)

*Mnemonic to remember the key features of Lentigines:*
**L** - **L**ips and mucosae can be involved
**E** - **E**dges are sharply defined
**N** - **N**o change with sun exposure
**T** - **T**ied to syndromes (e.g., Peutz-Jeghers syndrome)

> [!warning] Diagram Alert
> Clinical appearance showing a side-by-side comparison of light brown, ill-defined freckles on the face of a fair child versus dark brown, sharply defined lentigines on the mucosal surface of the lips in a patient with Peutz-Jeghers syndrome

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
