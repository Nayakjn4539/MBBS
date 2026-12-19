---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 458
---

### Surveillance of Drinking Water Quality

**Surveillance of drinking water** is a continuous public health measure intended to protect the community from water-borne diseases by ensuring the safety and acceptability of drinking water supplies. It involves the continuous scrutiny of the entire water supply system, from the source to the consumer's tap.

#### 🌟 Key Activities Included in Surveillance
*   **A**pproval of new water sources and waterworks.
*   **W**atershed protection against agricultural and industrial run-off.
*   **S**anitary surveys and continuous monitoring programmes.
*   **D**evelopment of codes of practice for well construction, pump installation, and plumbing.

#### 🔑 Core Elements of a Surveillance Programme
There are five essential pillars in the surveillance of drinking water quality. 

> **Mnemonic:** ***S**top **S**ipping **B**ad **B**rown **C**hemicals!*
> *   **S**top: **S**anitary survey
> *   **S**ipping: **S**ampling
> *   **B**ad: **B**acteriological surveillance
> *   **B**rown: **B**iological examination
> *   **C**hemicals: **C**hemical surveillance

> [!warning] Diagram Alert
> Flowchart illustrating the 5 core elements of drinking water surveillance: Sanitary Survey -> Sampling -> Bacteriological & Biological Exam -> Chemical Surveillance -> Action/Feedback

---

#### 1. Sanitary Survey
*   It is an **on-the-spot inspection and evaluation** of the entire water supply system by a qualified professional.
*   **Purpose:** To detect and correct faults, potential hazards, and deficiencies in the system.
*   It is an absolute prerequisite; without a sanitary survey, the adequate interpretation of laboratory analytical results is impossible.

#### 2. Sampling
Water sampling must be conducted with the rigorous thoroughness of a surgical operation using strict aseptic precautions.
*   **Containers:** Samples must be collected in clean, sterilized, glass-stoppered bottles made of neutral glass (e.g., *Winchester Quart bottles* of 2-liter capacity for chemical tests, and 200-250 ml capacity for bacteriological tests).
*   **Dechlorination:** If the water to be sampled contains chlorine, a small amount of *sodium thiosulfate* must be added to the bottle prior to sterilization to neutralize the chlorine and prevent it from killing bacteria during transit.
*   **Techniques:**
    *   *Taps:* Open fully and run water to waste for 2 minutes to flush the nozzle. For infrequently used taps, the nozzle should be sterilized by flaming, then cooled before collection.
    *   *Rivers/Lakes/Reservoirs:* Plunge the bottle neck downwards below the surface, then turn the mouth towards the current to avoid contamination from the hands.
    *   *Wells:* Pump the water to waste for about 2 minutes before collecting the sample from the discharge.
*   **Transport & Storage:** The sample must be packed in ice, transported swiftly, and analyzed **within 48 hours**.

#### 3. Bacteriological Surveillance
Bacteriological examination is the most crucial step to detect fecal pollution. The primary bacterial indicators are the *coliform group* of organisms, specifically *Escherichia coli*.

| **Indicator Organism** | **Significance in Water Surveillance** |
| :--- | :--- |
| ***Coliforms (E. coli)*** | Indicates **recent faecal pollution**. Ideal potable water should have *zero* E. coli per 100 ml. |
| ***Faecal streptococci*** | Provides vital confirmatory evidence of **recent faecal pollution** in doubtful cases. |
| ***Clostridium perfringens*** | Spores resist chlorination and drying. Indicates **remote/old faecal contamination** or a deficiency in filtration practices. |

**Key Bacteriological Tests:**
1.  *Presumptive Coliform Test (Multiple Tube Method):* Estimates the Most Probable Number (MPN) of coliforms per 100 ml of water. Water is inoculated into *McConkey's Lactose Bile Salt Broth* with bromocresol purple indicator. Fermentation producing acid and gas within 48 hours presumes coliform presence.
2.  *Confirmatory Tests (Eijkman Test):* Positive tubes are subcultured into brilliant green bile broth. *E. coli* is uniquely identified by its ability to produce gas from lactose at 44°C.
3.  *Membrane Filtration Technique:* A rapid test where a known volume of water is passed through a cellulose ester membrane. Bacteria are retained on the surface and directly cultured, yielding colony counts within 20 hours.
4.  *Colony Count:* Water is inoculated on nutrient agar.
    *   *At 37°C for 48 hrs:* Identifies potentially pathogenic, warm-blooded animal bacteria.
    *   *At 22°C for 72 hrs:* Identifies natural saprophytic water bacteria.
    *   *Standard Guideline:* Properly disinfected water should have a plate count of **0 at 37°C** and **<20 at 22°C**.

#### 4. Biological Examination
*   This step involves identifying *plankton*—microscopic organisms including algae, fungi, yeast, protozoa, rotifers, and minute worms.
*   These organisms often produce objectionable tastes and odours, disrupt water treatment processes, and serve as a reliable qualitative and quantitative **index of pollution**.

#### 5. Chemical Surveillance
*   Detects inorganic and organic pollutants originating from industrial and agricultural waste.
*   **Routine Parameters:** pH, colour, turbidity, chlorides, ammonia, biochemical oxygen demand (BOD), chlorine demand, and free residual chlorine.
*   **Specialized Analysis:** Includes screening for toxic heavy metals (lead, arsenic), persistent pesticides, and radiological activity.

---

#### 💡 Clinical Relevance
Effective surveillance of drinking water quality is the primary barrier preventing catastrophic outbreaks of alimentary tract infections. If surveillance detects a lapse—such as a sudden drop in free residual chlorine or a spike in coliform counts—immediate interventions (like super-chlorination) must be activated. Without these protocols, communities remain highly vulnerable to explosive water-borne epidemics such as **Cholera, Typhoid fever, Bacillary dysentery, Hepatitis A, and Hepatitis E**.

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
