---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 250
---

# Echinococcosis

### Echinococcosis (Hydatid Disease)

**Echinococcosis** (also known as **hydatid disease**) is a parasitic infection primarily caused by the larval stage of the tapeworm **Taenia echinococcus** (most notably *[[Echinococcus granulosus]]* and *[[Echinococcus multilocularis]]*). It is a significant health problem, especially in sheep-rearing regions.

#### Etiology and Host Cycle
*   **Causative Organism**: *Taenia echinococcus* (adult worm is extremely small, measuring about 0.5 cm).
*   **Definitive host**: Dog, wolf, fox, or jackal. The adult tapeworm resides in their intestines.
*   **Intermediate host**: Sheep and man. Humans act as accidental intermediate hosts.
*   **Mode of Transmission**: Ingestion of contaminated food or water containing ova from the feces of the infected definitive host.

> [!warning] Diagram Alert
> Flowchart depicting the life cycle of Echinococcus granulosus highlighting the definitive host (dog) and intermediate hosts (sheep/man), and the fecal-oral transmission route

#### Pathogenesis and Cyst Formation
1.  **Ingestion & Hatching**: Once the ova are swallowed by a human, they hatch in the small intestine, liberating a **6-hooked oncosphere**.
2.  **Tissue Penetration & Spread**: The oncosphere penetrates the intestinal wall and disseminates via the bloodstream.
3.  **Localization**: It most commonly lodges in the **liver**, but can also spread to the **[[lung]]**, **bones**, **kidneys**, or **brain**.
4.  **Cyst Development**: At the site of localization, it develops into a **hydatid cyst**.

##### Structure of the Hydatid Cyst
The hydatid cyst typically possesses a characteristic **3-layered wall**:
*   **Outer layer**: Composed of host fibrous tissue (host's inflammatory reaction).
*   **Middle layer**: A laminated, acellular layer.
*   **Inner layer**: The **germinal layer** that actively produces numerous daughter and granddaughter cysts, as well as protoscoleces.

> [!warning] Diagram Alert
> Cross-section of a hydatid cyst illustrating the outer host fibrous tissue layer, middle laminated layer, and inner germinal layer with daughter cysts

#### Clinical Features
Clinical manifestations heavily depend on the site, size, and integrity of the cysts, predominantly arising from local pressure effects. 
*   **Hepatic Involvement (Most Common)**:
    *   Greatly enlarged liver ([[Chronic Liver Disease|hepatomegaly]]).
    *   Palpable, rounded abdominal swelling.
    *   **Hydatid thrill**: A classical clinical sign elicited upon percussion over the hepatic swelling.
*   **Systemic Symptoms**: May be asymptomatic for years until the cyst grows large enough to compress adjacent structures.
*   **Complications**: 
    *   **Rupture/Leakage**: Leakage of **hydatid fluid** into surrounding tissues can cause severe allergic manifestations, ranging from mild [[urticaria]] to fatal **anaphylactic shock**.
    *   **Infection**: Suppuration (bacterial superinfection) within the cyst worsens the prognosis.
    *   *Note*: Spontaneous recovery is possible if the cyst dies, inspissates, and calcifies.

> **Mnemonic for common sites of Hydatid Cysts: LLBBK**
> **L**arge **L**arvae **B**uild **B**ig **K**idneys
> **L**iver (most common), **L**ungs, **B**rain, **B**ones, **K**idneys

#### Investigations
| Investigation Type | Specific Tests & Findings |
| :--- | :--- |
| **Hematology** | Marked **[[Pulmonary Eosinophilia\|eosinophilia]]** is frequently present. |
| **Imaging** | **Ultrasound** and **[[Computed Tomographyscan\|CT scan]]** of the abdomen/chest are investigations of choice to reveal the cystic nature, exact location, size, and presence of daughter cysts. |
| **Serology** | - **Hydatid ELISA test** (highly specific and commonly used).<br>- **Immunoelectrophoresis**.<br>- **Complement fixation test**.<br>- **Haemagglutination test**.<br>- **Latex-slide agglutination test**. |

#### Management
Management of echinococcosis is a combined surgical and medical approach.

**1. Surgical Management**
*   **Surgical excision** (or incision) is the primary definitive measure.
*   **CRITICAL CAUTION**: The cyst must **never be tapped** blindly. Puncture or leakage of hydatid fluid into the peritoneal or pleural cavity can trigger sudden death from **anaphylactic shock** and cause widespread secondary seeding (secondary echinococcosis).

**2. Medical Management**
*   **Role of Pharmacotherapy**: Medical treatment alone is generally unsatisfactory but is highly indicated as an adjunct to surgery (to reduce the risk of recurrence) or as primary therapy in inoperable/disseminated cases.
*   **Drug of Choice**: **[[Albendazole]]**.
*   **Dosage Protocol**: 
    *   *Children > 2 years*: 7.5 mg/kg (maximum up to 400 mg) twice daily for 28 days.
    *   *Cycle*: This 28-day course is followed by a 14-day drug-free break. The cycle is repeated for up to 2-3 cycles. 
*   **Monitoring**: Careful monitoring of **[[liver function tests]]** is strictly required during the administration of albendazole due to its potential hepatotoxicity.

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
