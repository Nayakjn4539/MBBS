---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 466
---

# Enlist the principal methods of refuse disposal. Describe

### Principal Methods of Refuse Disposal

The safe and sanitary disposal of refuse (solid waste) is essential for maintaining environmental sanitation. The principal methods of refuse disposal are:

1. **Dumping (Open Dumping)**
2. **Controlled Tipping (Sanitary Landfill)**
3. **Incineration**
4. **Composting**
5. **Manure Pits**
6. **Burial**

**Mnemonic to remember the methods:** 
**<u>D</u>umb <u>C</u>ows <u>I</u>n <u>C</u>hennai <u>M</u>ake <u>B</u>urps**
*   **D**umping
*   **C**ontrolled Tipping
*   **I**ncineration
*   **C**omposting
*   **M**anure Pits
*   **B**urial

---

### Methods of Refuse Disposal Used in Metropolitan Cities

In large metropolitan cities, the sheer volume of daily solid waste and the scarcity of available land dictate the methods of disposal. The following methods are predominantly utilized:

#### 1. Controlled Tipping (Sanitary Landfill)
This is considered the **most satisfactory method** of refuse disposal where suitable land is available.
*   **Mechanism:** It differs from ordinary dumping because the waste material is placed in a trench or prepared area, adequately compacted, and covered with a layer of earth at the end of each working day.
*   **Techniques used:** 
    *   *Trench method:* Used where level ground is available; long trenches (2-3m deep, 4-12m wide) are dug out.
    *   *Ramp method:* Best suited for moderately sloping terrains.
    *   *Area method:* Used for filling land depressions, disused quarries, and clay pits.
*   **Decomposition:** The temperature inside the buried refuse rises to over 60°C within 7 days, killing all pathogens and hastening decomposition. It takes 4 to 6 months for complete decomposition into an innocuous mass.

#### 2. Mechanical Composting (Aerobic Method)
*   **Mechanism:** Compost is manufactured on a large scale by processing raw materials. The refuse is first cleared of salvageable materials (rags, bones, metal, glass), pulverized into particles smaller than 2 inches, mixed with sewage or night soil, and then incubated in a rotating machine.
*   **Regulation:** Factors like carbon-nitrogen ratio, temperature, moisture, pH, and aeration are strictly controlled. The process is complete in 4 to 6 weeks.
*   **Usage:** The Government of India has recommended mechanical composting plants in selected large cities like Delhi, Mumbai, Chennai, Pune, and Hyderabad. 

#### 3. Dumping (Open Dumping)
*   **Mechanism:** Refuse is simply dumped in low-lying areas, acting partly as a method of land reclamation. 
*   **Usage:** Despite being condemned by WHO as an insanitary practice, it is heavily utilized in many Indian metropolitan cities (e.g., Kolkata disposes of refuse by dumping to reclaim land for cultivation).

#### 4. Incineration
*   **Mechanism:** A high-temperature dry oxidation process that hygienically burns refuse. 
*   **Usage:** It is the method of choice where land is strictly unavailable. However, it is not a popular method for municipal waste in India because Indian refuse contains a high proportion of fine ash, making burning difficult. It is primarily restricted to the disposal of **hazardous hospital/biomedical waste** in cities.

| Method | Suitability in Metros | Key Feature |
| :--- | :--- | :--- |
| **Sanitary Landfill** | Highly Suitable | Compaction and daily earth coverage |
| **Mechanical Composting** | Highly Suitable | Aerobic processing of pulverized waste |
| **Open Dumping** | Unsuitable (but widely practiced) | Uncovered accumulation of refuse |
| **Incineration** | Limited (Best for hospital waste) | High-temperature burning, reduces volume |

---

### Environmental Hazards Associated with Refuse Disposal

Unsorted and improperly managed refuse, particularly through **Open Dumping** and poorly managed landfills, poses severe environmental and public health hazards:

1. **Water Pollution (Leachate Generation):** 
   Continuous dumping of solid waste leads to the formation of a highly toxic liquid known as *leachate* (produced as chemicals react with each other and rainwater percolates). Over decades, this leachate seeps through the subsoil and grossly contaminates the groundwater. It is highly toxic, considered by some estimates to be much more hazardous than arsenic. Drainage from dumps also pollutes surface water.
2. **Vector Breeding and Vermin:** 
   Open refuse is a massive breeding ground for flies, mosquitoes, and rodents. It is estimated that 70,000 flies can breed in just one cubic foot of garbage. This facilitates the mechanical transmission of diseases.
3. **Air Pollution and Wind Dispersal:** 
   Loose refuse is easily dispersed by the action of the wind, spreading dust and pathogens. Furthermore, the accidental or spontaneous catching of fire in dry refuse dumps emits harmful gases and carcinogenic chemicals into the atmosphere.
4. **Soil Pollution:** 
   Accumulation of non-biodegradable materials (plastics, heavy metals) degrades soil quality. Pathogens like *Ascaris* eggs and *Salmonella* can survive in polluted soil for extended periods (up to 2 years and 70 days, respectively).
5. **Nuisance and Esthetic Degradation:** 
   Decomposing refuse emits highly offensive odors (hydrogen sulfide, ammonia) and presents an unsightly appearance, severely degrading the quality of life for nearby residents.

---

**Clinical Relevance**
Improper refuse disposal creates an ecological niche that drives epidemics in urban areas. Vectors thriving on refuse dumps directly increase the incidence of vector-borne and rodent-borne diseases (e.g., Malaria, Dengue, Plague, and Murine typhus). Contaminated groundwater via toxic leachate leads to heavy metal poisoning and outbreaks of alimentary infections like Cholera, Typhoid, Dysentery, and Infective Hepatitis. 

> [!warning] Diagram Alert
> A flowchart showing the pathways of environmental contamination from an open refuse dump, illustrating leachate seeping into the groundwater table, gaseous emissions into the air, and vector breeding leading to human infection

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
