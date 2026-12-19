---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 474
---

# What are the methods of biological control of

### Methods of Biological Control of Mosquito Larvae

Biological control of mosquitoes involves the introduction of natural enemies or pathogens to limit the breeding and survival of mosquito larvae in their aquatic habitats. This approach minimizes environmental pollution caused by toxic chemical insecticides and combats the growing problem of insecticide resistance. 

> [!warning] Diagram Alert
> Flowchart illustrating the different categories of biological control agents (Fish, Bacteria, Fungi, Predator Mosquitoes) attacking mosquito larvae in an aquatic habitat

Here are the primary methods and agents used in the biological control of mosquito larvae:

#### 1. Larvivorous Fishes
The introduction of small, larvivorous fishes into water bodies is a highly successful and widely used biological control measure, particularly in the urban malaria schemes in India.
*   ***Gambusia affinis*:*** A surface-feeding fish that is highly effective at hunting down both *Anopheles* and *Culex* larvae. 
*   ***Poecilia reticulata* (Lebistes reticulatus):** Commonly known as the Guppy or Barbados Millions. 
*   **Application Sites:** These fishes are best utilized in burrow pits, sewage oxidation ponds, ornamental ponds, farm ponds, and cisterns.

#### 2. Biocides (Bacterial Agents)
Certain spore-forming bacteria produce potent, specific toxins that are lethal to mosquito larvae upon ingestion but remain harmless to humans, wildlife, and beneficial insects.
*   ***Bacillus thuringiensis israelensis* (Bti):** Produces crystalline insecticidal proteins that destroy the gut of the mosquito larvae.
*   ***Bacillus sphaericus*:** Another bacterium effective in killing mosquito larvae, particularly *Culex* species, and has the ability to recycle and persist in polluted waters.
*   **Formulations:** Available as granules, wettable powders, or briquettes which can be applied directly to standing water or irrigation fields. 

#### 3. Pathogenic Fungi
*   ***Coelomomyces* species:** These are specialized fungi known to be highly pathogenic exclusively to mosquito larvae. They parasitize the larvae and ultimately kill them before they can mature into adult mosquitoes.

#### 4. Predator Mosquitoes
*   ***Toxorhynchites splendens*:** This is a unique, large species of mosquito. Its larvae are entirely predatory and aggressively feed on the larvae of other disease-transmitting mosquitoes (like *Aedes*) sharing the same breeding container. The adult *Toxorhynchites* do not suck blood, making them completely safe for humans.

---

### 📝 Summary Table of Biological Agents

| Category | Biological Agent | Target / Mechanism |
| :--- | :--- | :--- |
| **Larvivorous Fish** | *Gambusia affinis*, *Poecilia reticulata* | Surface feeders; actively hunt and eat larvae. |
| **Bacterial Biocides** | *Bacillus thuringiensis* (Bti), *B. sphaericus* | Ingestion causes gut destruction via toxins. |
| **Fungi** | *Coelomomyces* spp. | Parasitizes and kills larvae. |
| **Predatory Mosquito**| *Toxorhynchites splendens* | Its larvae eat other mosquito larvae. |

---

### 🧠 Mnemonic to Remember the Agents
**"<u>G</u>ambling <u>P</u>enguins <u>B</u>ite <u>C</u>razy <u>T</u>oads"**
*   **G**ambling = ***G*ambusia affinis** (Fish)
*   **P**enguins = ***P*oecilia reticulata** (Fish)
*   **B**ite = ***B*acillus** (*Bti* & *B. sphaericus*)
*   **C**razy = ***C*oelomomyces** (Fungi)
*   **T**oads = ***T*oxorhynchites splendens** (Predator mosquito)

---

### 🏥 Clinical & Public Health Relevance
*   **Vector-Borne Disease Control:** Essential for the integrated vector management (IVM) of deadly diseases like Malaria, Dengue, Chikungunya, and Lymphatic Filariasis.
*   **Combating Resistance:** Mosquitoes rapidly develop resistance against chemical agents (like DDT or Malathion). Biological agents bypass this resistance pathway completely. 
*   **Eco-Friendly:** Biological control is highly sustainable, prevents toxic biomagnification in the food chain, and protects non-target aquatic flora and fauna.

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
