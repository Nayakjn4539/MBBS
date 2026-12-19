---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 624
---

# Congenital Toxoplasmosis

**Etiological Agent:** *[[Toxoplasma gondii]]* (an obligate intracellular sporozoan parasite).

> [!warning] Diagram Alert
> flowchart showing the transmission of toxoplasma gondii from cat feces and undercooked meat to pregnant mother and transplacentally to the fetus

#### Epidemiology and Transmission
*   **Mode of Transmission:** Acquired via vertical transmission (transplacental transmission) from an acutely infected mother to the fetus.
*   **Maternal Acquisition:** Pregnant women typically acquire the primary infection by:
    *   Ingestion of tissue cysts containing bradyzoites from raw or undercooked meat (e.g., pork, lamb, beef).
    *   Ingestion of sporulated oocysts excreted in cat feces (via contaminated soil, water, or cat litter boxes).
*   **Significance:** It is a classic component of [[Congenital Malformations of Newborn#TORCH Infections|TORCH infections]] (a group of agents causing [[congenital infections]]). Incidence is approximately 1 per 1,000 live births. It is an important cause of repeated abortion and infertility.
*   **Timing of Infection:** 
    *   Infections occurring in the **first trimester** result in the most severe fetal abnormalities, though transmission rates are lowest during this period.
    *   Infections in the **third trimester** have a higher transmission rate but usually result in milder or subclinical symptoms at birth.

#### Clinical Manifestations
Congenital toxoplasmosis can be severe and life-threatening to the developing fetus. 

**Mnemonic:** Remember the classic triad of congenital toxoplasmosis with **"CHIC"**
*   **C**horioretinitis
*   **H**ydrocephalus
*   **I**ntracranial **C**alcifications

| System/Category | Clinical Features |
| :--- | :--- |
| **Neurological** | [[Hydrocephalus]], [[Congenital Toxoplasmosis\|microcephaly]], diffuse intracerebral calcifications (neural toxoplasmosis), psychomotor disturbances, seizures, and altered mental status. |
| **Ocular** | Severe chorioretinitis (a major cause of blindness in newborns). |
| **Pregnancy Outcomes** | Spontaneous abortion, stillbirth, fetal death. |

#### Laboratory Diagnosis
Diagnosing congenital toxoplasmosis requires maternal testing and fetal/neonatal confirmation.

| Diagnostic Method | Description / Targets |
| :--- | :--- |
| **Serology (Antibody Detection)** | • **Sabin-Feldman dye test**: The gold standard test detecting specific [[immunoglobulins]].<br>• **[[Enzyme-Linked Immunosorbent Assay\|ELISA]]** and **IFA**: Used to detect specific IgM and IgG antibodies. |
| **Avidity Testing** | • **IgG avidity test**: Extremely useful in pregnant women. Low avidity indicates a recent/acute infection, whereas high avidity rules out an acute infection in the past 3-4 months. |
| **Molecular Methods** | • **[[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)**: Highly sensitive and specific. Used to detect *Toxoplasma gondii* specific DNA in [[amniotic fluid]], fetal blood, or neonatal [[cerebrospinal fluid]]. |
| **Animal Inoculation** | • Intraperitoneal inoculation of clinical samples into healthy mice. Mice die in 7–10 days, and peritoneal fluid/spleen aspirates show comma-shaped tachyzoites. |
| **Imaging Methods** | • **Ultrasound** or **[[Computed Tomographyscan\|CT scan]]**: Used to detect intracerebral calcifications and hydrocephalus in the fetus/infant. |

#### Treatment
The choice of antimicrobial agents depends on the pregnancy status and whether the fetus is already infected.

*   **Pregnant Women (Prophylaxis for fetus):** [[Spiramycin]] is the drug of choice (DOC) to prevent transmission to the fetus (it concentrates in the placenta but does not cross well).
*   **Confirmed Fetal Infection & Neonates:** A combination of **[[Pyrimethamine]]** + **[[Sulfadiazine]]** (along with folinic acid/leucovorin to prevent bone marrow suppression).

#### Prevention and Prophylaxis
*   **Antenatal screening**: Routine screening for *Toxoplasma* antibodies in women of childbearing age/pregnant women.
*   **Dietary measures**: Consumption of thoroughly cooked meat and avoiding raw/cured meats.
*   **Hygiene**: Proper hand hygiene, avoiding contact with cat feces, and keeping pregnant women away from cleaning the cat's litter box.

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
