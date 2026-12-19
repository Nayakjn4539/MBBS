---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 168
---

# Name the vector of dengue. Describe its habits

### **Vector of Dengue**

The principal and most highly efficient vector for the transmission of the Dengue virus is the female **_Aedes aegypti_** mosquito. *Aedes albopictus* serves as a secondary vector in certain regions, partially invading peripheral and semi-urban areas.

---

### **Habits of _Aedes aegypti_**

*Aedes aegypti* is a unique mosquito with distinct biological and ecological characteristics that make it a formidable transmitter of viral diseases:

*   **Morphology:** It is easily distinguished by striking white stripes on its black body and banded legs, earning it the popular name **"Tiger Mosquito"**.
*   **Breeding Habits:** It breeds almost exclusively in **clean, stagnant artificial water collections** in and around human dwellings. Preferred breeding sites include discarded tins, broken bottles, fire buckets, flower pots, coconut shells, earthen pots, old tires, and overhead tanks.
*   **Biting Time:** Unlike most mosquitoes, it is a **day-time biter**, with peak biting activity occurring during the early morning and late afternoon hours.
*   **Feeding Behavior (Nervous Feeder):** It is highly domesticated and **strongly anthropophilic** (prefers human blood). It is notoriously known as a **"nervous feeder"**, meaning it is easily disturbed and will bite multiple hosts to complete a single blood meal. 
*   **Gonotrophic Cycle (Discordant Species):** It requires more than one blood meal to complete its gonotrophic cycle (egg development).
*   **Resting Habits:** It is primarily **endophagic and endophilic** (rests indoors in dark, cool corners, under furniture, or inside empty pots).
*   **Flight Range:** It has an extremely limited flight range, usually **less than 100 meters** (110 yards) from its breeding spot. 
*   **Vectorial Capacity:** After an infective blood meal, the *extrinsic incubation period* (time for the virus to multiply in the mosquito's salivary glands) is 8 to 10 days. Once infected, the mosquito remains infective for life. It also exhibits **transovarian transmission**, passing the dengue virus directly to its eggs.

**Mnemonic to remember _Aedes aegypti_ habits:**
> **TIGER**
> **T** - **T**iger mosquito (striped body/legs)
> **I** - **I**ntermittent/Nervous feeder (bites multiple people for one meal)
> **G** - **G**enerates eggs in artificial clean water
> **E** - **E**ndophilic & Endophagic (rests and bites indoors)
> **R** - **R**estricted flight range (<100 meters)

---

### **Control Measures for Dengue Vectors**

Since no specific antiviral cure exists for Dengue, vector control remains the cornerstone of disease prevention. This requires an integrated vector management (IVM) approach:

**1. Anti-Larval Measures (Source Reduction)**
This is the most permanent and effective way to control *Aedes* mosquitoes.
*   **Environmental Control:** Eliminate artificial water-holding containers like discarded tires, broken bottles, and coconut shells. Properly cover water storage containers and overhead tanks. Observe a **"Weekly Dry Day"** by emptying and drying water coolers and flower vases once a week to break the larval cycle.
*   **Chemical Control:** **Temephos (Abate)** at a concentration of 1.0 ppm is a highly effective, low-toxicity larvicide used safely in domestic water storage containers.
*   **Biological Control:** Introduction of larvivorous fish, such as *Gambusia affinis* or *Poecilia reticulata* (guppy), in ornamental ponds, fountains, and large open water bodies.

**2. Anti-Adult Measures**
*   **Space Sprays:** During an epidemic, **Ultra-Low Volume (ULV) fogging** using Malathion or Fenitrothion is utilized outdoors to quickly knock down the infected adult mosquito population. Space spraying with Pyrethrum extract can also be used for immediate contact-poisoning. 

**3. Personal Prophylaxis**
*   **Clothing:** Wear full-sleeved shirts and full pants to minimize exposed skin.
*   **Repellents:** Use mosquito repellent creams, liquids, or coils containing chemicals like **DEET** (N,N-diethyl-m-toluamide), picaridin, or benzyl benzoate on exposed skin.
*   **Mosquito Nets:** Use bed-nets, specifically for resting infants, pregnant women, and the elderly during the day. The net should have at least 150 holes per square inch with an aperture diameter of less than 0.0475 inches. *Insecticide-Treated Bed Nets (ITBNs)* are also highly recommended.
*   **House Screening:** Screening doors and windows with 16-mesh copper or bronze gauze.

**4. Legislative and Community Measures**
*   **Civic Bye-Laws:** Implementation and strict enforcement of building bye-laws to prevent mosquitogenic conditions during and after construction work.
*   **Community Participation:** Intensive health education to foster community-wide source reduction campaigns.

| Control Category | Key Intervention | Target Stage |
| :--- | :--- | :--- |
| **Environmental** | Source reduction, Weekly dry day, Covering tanks | Eggs / Larvae |
| **Chemical** | Temephos (Abate 1 ppm) | Larvae |
| **Biological** | *Gambusia affinis*, *Poecilia* | Larvae |
| **Space Spraying** | Malathion / Fenitrothion ULV fogging | Adult Mosquito |
| **Personal** | DEET repellents, Bed-nets, Window screens | Adult Mosquito |

---

### **Clinical Relevance in Community Medicine**

*   **Household Clustering:** Because *Aedes aegypti* is a "nervous feeder", a single infected mosquito will frequently bite multiple family members sequentially to secure a full blood meal. This feeding behavior explains why **Dengue cases typically present as explosive clusters within a single household or immediate neighborhood**. 
*   **Surveillance Indices:** Entomological surveillance relies on tracking the **House Index**, **Container Index**, and **Breteau Index**. Under International Health Regulations, the *Aedes aegypti* index must be strictly kept below **1%** within a 400-meter perimeter of all international airports and seaports to prevent the importation and spread of Yellow Fever, which shares the exact same vector.

> [!warning] Diagram Alert
> Flowchart demonstrating the life cycle of the Aedes aegypti mosquito and a visual map of common household breeding sites emphasizing source reduction points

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
