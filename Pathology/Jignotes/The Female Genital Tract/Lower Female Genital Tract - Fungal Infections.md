---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 780
---

# Lower Female Genital Tract - Fungal Infections

### Fungal Infections of the Lower Female Genital Tract

Fungal infections of the lower female genital tract are predominantly opportunistic, arising when there is a disruption in the normal vaginal flora or an immunocompromised state. The most common clinical presentation is Vaginal candidiasis (also known as Moniliasis or monilial vaginitis).

#### Etiological Agents
*   **[[Candida albicans]]**: The most common causative agent, responsible for the vast majority of mycotic vaginal infections.
*   **Torulopsis glabrata**: Responsible for less than 10% of mycotic vaginal infections. It is a closely related organism but differs slightly in morphology.

#### Predisposing (Risk) Factors
Fungal organisms like *Candida* are often commensals that shift to a pathogenic state under specific conditions. 

*Mnemonic to remember risk factors:* **DOPA**
*   **D** – **[[Diabetes mellitus]]** (Hyperglycemic state favors fungal growth)
*   **O** – **[[Oral contraceptive pills]]** (Hormonal changes alter the vaginal microenvironment)
*   **P** – **Pregnancy** (High estrogen levels increase vaginal glycogen, promoting fungal proliferation)
*   **A** – **Antibacterial agents** / Broad-spectrum antibiotics (Destroys competing normal bacterial flora like *Lactobacilli*)

#### Clinical Features
*   **Intense Pruritus:** Severe itching in the vaginal and vulvar regions.
*   **Characteristic Discharge:** Thick, yellow, curd-like (cottage cheese-like) vaginal discharge.
*   **Mucosal Lesions:** Formation of a dirty-looking [[Diphtheria|Pseudomembrane]] of fungi and inflammatory debris covering the Vaginal mucosa. 
*   **Extension:** The infection can easily extend outwardly to involve the vulva (**[[Vulvovahinitis#Vulvovaginitis|Vulvovaginitis]]**) and the perineum.

#### Morphology and Cytopathology
Diagnosing fungal infections of the lower female genital tract relies heavily on identifying the organisms in a **Pap smear** or tissue biopsy using special stains.

##### 1. Candida albicans
Exhibits a characteristic biphasic morphological pattern (dimorphism):
*   **Yeast form:** Appears as small (4–6 μm), thin-walled, round to oval budding organisms with inconspicuous capsules.
*   **Fungal form (Pseudohyphae):** Appears as thin, elongated, pseudoseptate, bamboo-like filaments. These represent budding yeast cells that remain joined end-to-end at constrictions, simulating true fungal hyphae. The presence of Pseudohyphae is an important diagnostic clue for tissue invasion by *C. albicans*.

##### 2. Torulopsis glabrata
*   Appears exclusively as round budding organisms surrounded by thick capsule-like halos.
*   *Key difference:* It does **NOT** form Pseudohyphae *in vivo*.

> [!warning] Diagram Alert
> Morphological features of Candida albicans showing both budding yeast forms and elongated pseudohyphae in a Pap smear

#### Special Histochemical Stains
While organisms can be seen on routine H&E or Pap stains, special stains highlight the fungal cell walls:
| Stain | Diagnostic Utility |
| :--- | :--- |
| **Silver Methenamine** | Stains fungal walls black, sharply outlining both yeast forms and pseudohyphae against a pale background. |
| **Periodic acid-Schiff (PAS)** | Stains the complex carbohydrates in the fungal cell walls a deep magenta/pink-red color. |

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
