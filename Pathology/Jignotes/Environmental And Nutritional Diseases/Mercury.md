---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 315
---

# Mercury

### Mercury Toxicity

Mercury is a toxic heavy metal that poses significant environmental and occupational hazards. Its toxicity depends largely on its chemical form—whether it is inorganic or organic. The accumulation of mercury in the body primarily damages the [[central nervous system]] (CNS), the kidneys, and the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

#### Pathogenesis and Mechanism of Injury
*   **Binding to Proteins:** Both organic and inorganic forms of mercury bind with high affinity to the **sulfhydryl groups** of various cellular proteins, interfering with their normal structure and enzymatic functions.
*   **Role of Glutathione:** Intracellular **[[Glutathione]] (GSH)** acts as the principal protective mechanism against mercury toxicity. By acting as a sulfhydryl donor, GSH binds to mercury and helps mitigate its damaging effects on the CNS and the kidneys.

#### Forms of Mercury and Target Organs
The toxicity profile of mercury varies significantly based on its chemical state:

| Form of Mercury | Major Target Organ | Key Characteristics |
| :--- | :--- | :--- |
| **Inorganic Mercury** | Kidneys | Found in dental amalgams and industrial wastes. Poorly absorbed in the gut but highly nephrotoxic when it reaches the kidneys. |
| **Organic Mercury** (e.g., Methyl mercury) | Central nervous system (CNS) | Highly lipid-soluble. Readily absorbed in the GI tract (almost 90%) and easily crosses the blood-brain barrier and the placenta. |

#### Sources of Exposure
*   **Historical Uses:** In the past, inorganic mercury was used in pigments for cave paintings, cosmetics, diuretics, and even as a medical remedy for [[syphilis]].
*   **Modern Occupational/Environmental Sources:** 
    *   **Dental amalgams**: Release small amounts of mercury vapors.
    *   **Industrial Waste:** Discharged into rivers, bays, and oceans from factories (e.g., plastics, fertilizer plants) and gold mining operations.
*   **The Food Chain:** Inorganic mercury from the natural degassing of the earth's crust or industrial waste is converted into highly neurotoxic **methyl mercury** by aquatic bacteria. This organic mercury bioaccumulates in the food chain, reaching extremely high concentrations in **carnivorous fish** (e.g., swordfish, shark, tuna, bluefish, and pike). Human consumption of these contaminated fish is the most common route of exposure.
*   **Fungicides:** Acute mass exposures have occurred from consuming bread made from grain treated with a methyl mercury-based fungicide (e.g., the 1971 episode in Iraq, which resulted in hundreds of deaths).

#### Clinical and Pathological Manifestations

**1. Neurotoxicity (CNS Damage)**
Organic mercury is highly lipid-soluble, facilitating its accumulation in the brain. The developing fetal brain is exceptionally sensitive to methyl mercury.
*   **In Utero Exposure:** Transplacental transfer can cause devastating effects on the foetus, leading to:
    *   Delayed developmental milestones
    *   Abnormal reflexes
    *   **[[Cerebral palsy]]**
    *   Sensorineural deafness and blindness
    *   Intellectual disability and major CNS defects
*   **Pathology:** Chronic toxicity results in widespread neuronal damage, leading to **cerebral and cerebellar atrophy**, disturbing neuromotor, cognitive, and behavioral functions.

**2. Nephrotoxicity**
The kidneys are the primary target for inorganic mercury.
*   Mercury concentrates in the renal tubules, leading to **[[Acute kidney Injury|acute tubular necrosis]]** (specifically proximal tubular necrosis).
*   This damage can precipitate acute **[[Acute renal failure|renal failure]]**.

**3. Gastrointestinal Tract**
Because of its high lipid solubility, almost 90% of ingested organic mercurial compounds are readily taken up by the GI tract.
*   Ingestion of toxic amounts causes direct mucosal injury to the gut.
*   Manifestations include severe mucosal **ulcerations** and **bloody diarrhea**.

#### Notable Historical Episode: Minamata Disease
**Minamata disease** is the prototypical severe neurological syndrome caused by mercury poisoning. It was named after the widespread mortality and morbidity observed in Minamata Bay and the Agano River in Japan. A local chemical factory discharged inorganic mercury into the bay, which marine bacteria converted into methyl mercury. The local population, who relied heavily on the contaminated fish as a food source, developed severe neurological defects, particularly children exposed *in utero*.

> [!warning] Diagram Alert
> Flowchart illustrating the bioaccumulation of mercury: Industrial waste (Inorganic Mercury) -> Conversion by aquatic bacteria -> Methyl mercury -> Plankton -> Small fish -> Carnivorous fish (Shark, Tuna) -> Human consumption -> CNS accumulation and Neurotoxicity

> **Mnemonic for Mercury Toxicity:**
> **MAD FISH**
> **M** - **M**inamata disease / **M**ethyl mercury
> **A** - **A**trophy (Cerebral and cerebellar)
> **D** - **D**eafness & blindness
> **F** - **F**ood chain (Carnivorous **FISH** like shark and swordfish)
> **I** - **I**n utero exposure is devastating (Cerebral palsy)
> **S** - **S**ulfhydryl group binding (Pathogenesis)
> **H** - **H**igh lipid solubility (Crosses BBB and placenta)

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
