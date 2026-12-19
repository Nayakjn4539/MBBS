---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 132
---

# Enumerate the arthropods of medical importance. control measures

### Arthropods of Medical Importance

Arthropods are responsible for transmitting a vast number of communicable diseases and are categorized into three main classes of medical significance.

**Mnemonic to remember the classes:** ***I A***m ***C***reepy! 
*   ***I***nsecta
*   ***A***rachnida
*   ***C***rustacea

**Mnemonic to remember Class Insecta:** ***M***any ***F***lies ***L***ike ***F***at ***B***ugs! 
(*M*osquitoes, *F*lies, *L*ice, *F*leas, *B*ugs)

| Class | Major Types | Examples |
| :--- | :--- | :--- |
| **Insecta (Hexapoda)** | Mosquitoes | *Anopheles*, *Culex*, *Aedes*, *Mansonia*, |
| | Flies | Houseflies, Sandflies, Tsetse flies, Blackflies |
| | Human Lice | Head louse, Body louse, Crab louse, |
| | Fleas | Rat fleas, Sand fleas |
| | Bugs | Reduviid bugs (Kissing bugs), |
| **Arachnida (Octopoda)** | Ticks | Hard ticks (*Ixodidae*), Soft ticks (*Argasidae*),, |
| | Mites | Trombiculid mites (Chiggers), Itch mites, |
| **Crustacea** | Copepods | *Cyclops* (Water flea), |

---

### Control Measures in Urban Areas

In urban settings, the primary focus of arthropod control is directed at mosquitoes (*Anopheles stephensi* for urban malaria and *Aedes aegypti* for Dengue/Chikungunya). Because urban vectors heavily utilize man-made water containers, the control strategy primarily revolves around **recurrent anti-larval measures** and **legislative enforcement** under frameworks like the **Urban Malaria Scheme (UMS)**. 

> [!warning] Diagram Alert
> Flowchart depicting the integrated approach to urban vector control, classifying interventions into Anti-larval, Anti-adult, Legislative, and Personal Protection measures

#### 1. Anti-Larval Measures (Primary Strategy)
Since applying indoor residual sprays is practically difficult and often unacceptable to urban populations, attacking the larval stage is the cornerstone of urban control.

*   **Environmental Control (Source Reduction):**
    *   <u>Overhead Tanks:</u> Lids must be checked and maintained on a monthly basis, and leakages repaired immediately. This is the most effective intervention.
    *   <u>Underground/Open Tanks:</u> Proper cover-up of all underground storage tanks.
    *   <u>Animal Tanks:</u> Open water tanks used for animals must be completely dried once a week.
    *   <u>Solid Waste:</u> Never throw discarded tires, tins, or broken bottles in the open as they act as artificial breeding collections for *Aedes* mosquitoes. 
*   **Biological Control:**
    *   Introduction of larvivorous fish, specifically ***Gambusia affinis*** (surface feeder) and ***Poecilia reticulata*** (Guppy), into ornamental tanks, fountains, and slow-moving streams.
*   **Chemical Control (Larvicides):**
    *   Used in water bodies where fish cannot be introduced.
    *   <u>Temephos (Abate):</u> The least toxic and highly effective organophosphorus larvicide. Used at a concentration of **1 ppm** and is exceptionally safe for domestic water containers.
    *   <u>Other Larvicides:</u> Fenthion, Malathion, and Malarial Larvicidal Oil (MLO). 

#### 2. Anti-Adult Measures
*   **Space Spraying:** Space spraying or ultra-low volume (ULV) fogging using Pyrethrum extract, Malathion, or Fenitrothion is utilized. 
*   Pyrethrum acts as a contact "nerve poison" giving an immediate knock-down effect, though it lacks residual action. 
*   In urban settings, space spraying is usually restricted to the peripheral belts (1/2 to 1 mile) or utilized specifically during outbreak scenarios.

#### 3. Legislative Measures
*   **Civic and Building Bye-laws:** Promulgation and strict implementation of laws to prevent mosquito breeding during and after construction work. 
*   Open tanks used for cement curing at construction sites must be treated with larvicides on a weekly basis. 
*   Public health engineers must ensure proper drainage designs and periodic flushing of water-logged areas.

#### 4. Personal Prophylaxis
*   **Mosquito Nets:** Must contain at least **150 holes per square inch** (always < 285 holes) and the diameter of each hole should be less than **0.0475 inches** (1.2 mm).
*   **Repellents:** Application of DEET (*N,N-diethyl-m-toluamide*), Picardin, Allethrin, or Ethyl hexanediol to exposed skin.
*   **Screening:** Buildings should be screened with copper or bronze gauze possessing 16 meshes to the inch.

> **Clinical Relevance:** *Anopheles stephensi* (the vector for urban malaria) readily breeds in clean water inside overhead tanks and cisterns, whereas *Aedes aegypti* (the vector for Dengue and Chikungunya) breeds in artificial man-made containers like coolers and discarded tires. Therefore, purely relying on clinical treatment without aggressive environmental source reduction in urban areas inevitably leads to repeated outbreaks and treatment failure.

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
