---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 604
---

# Trichomoniasis

#### Etiology and Classification
*   **Causative Agent:** [[Trichomonas vaginalis]]
*   **Classification:** Protozoan flagellate
*   **Life Cycle:** Exists *strictly* as a trophozoite; there is **no cyst stage** in its life cycle.

#### Morphology of the Parasite
*   **Shape & Size:** Pear-shaped (pyriform) flagellate, measuring 5–15 µm in length.
*   **Motility Apparatus:** Possesses 4 anterior [[flagella]] and a short undulating membrane that extends up to half the length of the body, providing a characteristic rapid, jerky, or twitching motility.
*   **Internal Structures:** Features a prominent axostyle (a rigid central rod-like structure) that protrudes from the posterior end.

> [!warning] Diagram Alert
> schematic diagram of Trichomonas vaginalis trophozoite showing the anterior flagella, undulating membrane, nucleus, and protruding axostyle

#### Epidemiology and Pathogenesis
*   **Transmission:** It is a sexually transmitted disease (STD). Infection is transmitted via sexual intercourse. 
*   **Pathogenesis:** 
    *   Normal vaginal pH is highly acidic (~4.0), which naturally inhibits the parasite. 
    *   Trichomonas vaginalis thrives optimally at a pH of ~6.0. Therefore, abnormal vaginal alkalinity favors the acquisition and proliferation of the disease.
    *   The pathogen directly infects the squamous epithelium of the urogenital tract.

#### Clinical Manifestations
**In Females:**
*   **Primary Presentation:** Vaginitis, [[Vulvovahinitis#Vulvovaginitis|vulvovaginitis]], and cervicitis.
*   **Symptoms:** Copious, yellowish-green, malodorous (fishy/foul) vaginal discharge accompanied by mild pruritus (itching) and [[dyspareunia]] (pain during coitus).
*   **Clinical Signs:** Mucosal inflammation of the [[vagina]], [[vulva]], and cervix. In severe cases, it can cause colpitis macularis (macular erythematous lesions on the cervix, classically described as a "strawberry cervix").
*   **Complications:** Rarely associated with pyosalpinx, endometritis, infertility, cervical erosions, and low birth weight in neonates.

**In Males:**
*   **Primary Presentation:** Often asymptomatic, serving as silent carriers.
*   **Symptoms:** Can present as nongonococcal urethritis (NGU) with a thin, white urethral discharge, or dysuria.
*   **Other Sites of Infection:** The organism can invade the prostate and [[seminal vesicles]], rarely leading to [[prostatitis]] or epididymitis.

#### Laboratory Diagnosis
*   **Specimen Collection:** Vaginal discharge, urethral secretions, prostatic fluid, or urine.
*   **Direct Microscopy:** 
    *   **Saline Wet Mount:** The primary and quickest method to visualize highly motile, jerky trophozoites amidst abundant polymorphonuclear leukocytes (pus cells).
*   **Staining:** 
    *   Acridine orange fluorescent stain or permanent stains (like Giemsa) can be used to visualize the morphology if parasite load is low.
*   **Culture:** 
    *   Grown on Hollander's modification of TYM medium or in cell lines like the McCoy cell line (highly sensitive, detecting as few as 3 trophozoites/mL).
*   **Immunological & Molecular Tests:** 
    *   Direct fluorescent antibody test (DFA).
    *   Multiplex PCR allows simultaneous detection and differentiation of multiple agents causing STDs.

#### Differential Diagnosis of Vaginitis
| Etiology | Trichomonas vaginalis | [[Candida albicans]] | [[Gardnerella vaginalis]] |
| :--- | :--- | :--- | :--- |
| **Discharge Characteristics** | Yellow-green, malodorous | Curdy white, thick | Thin white, "fishy" amine odor |
| **Pruritus (Itching)** | Mild to moderate | Severe | None to mild |
| **Microscopic Finding** | Motile pear-shaped trophozoites | Budding yeast cells and pseudohyphae | Clue cells (epithelial cells studded with bacteria) |

#### Treatment
*   **Drug of Choice:** [[Metronidazole]] or [[Tinidazole]].
*   **Critical Treatment Protocol:** *Both* (or all) sexual partners must be treated simultaneously, regardless of whether the partner is symptomatic, to prevent "ping-pong" reinfection.
*   **Vaccine:** Currently, no vaccine is available, although trials targeting the 100 kDa protein are under investigation.

> **Mnemonic for Trichomoniasis:**
> **T-R-I-C-H**
> **T**rophozoite ONLY (No cyst stage)
> **R**x is Metronidazole
> **I**tchy, yellow-green discharge
> **C**ervix looks like a strawberry (colpitis macularis)
> **H**usband/partner MUST be treated too!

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
