---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 103
---

# Ticks

### Ticks and Tick-Borne Diseases

Ticks belong to the class Arachnida and the order Acarina. Unlike insects which have three body segments, ticks possess only two: a cephalothorax and an abdomen. The adult and nymph stages feature four pairs of legs, while the larval forms have only three pairs (six legs). 

Ticks are broadly classified into two major families:
*   **Ixodidae**: Hard ticks. These are the ticks that remain firmly attached to the host for prolonged periods during feeding.
*   **Argasidae**: Soft ticks. 

> [!warning] Diagram Alert
> anatomical differences between Ixodidae (hard ticks) and Argasidae (soft ticks), highlighting the scutum and mouthparts

#### Pathophysiology of the Tick Bite
The female hard tick attaches itself to the skin by inserting its proboscis (specifically the hypostome) into the superficial vessels to suck blood. 
*   The initial insertion is generally painless and goes unnoticed by the host.
*   The attached tick slowly engorges over several days and then detaches and falls off.
*   Due to its appearance while engorging, patients frequently mistake an attached tick for a new [[melanocytic nevus]] (mole).

#### Direct Clinical Manifestations of Tick Bites

**1. Tick Bite Pyrexia**
During the 7 to 12 days that the tick is attached and engorging, the patient may develop systemic symptoms.
*   **Symptoms:** [[Fever]], chills, headache, abdominal pain, and vomiting.
*   **Resolution:** General symptoms characteristically subside within 12 to 36 hours following the complete removal of the engorged tick.

**2. Tick Paralysis**
A severe and potentially fatal condition, mostly affecting children, carrying a mortality rate of approximately 10% if unrecognized.
*   **Causative Vectors:** *Dermacentor* ticks in North America and *[[Ticks|Ixodes]]* ticks in Australia. *Dermacentor* ticks characteristically attach to the scalp, where they easily go unnoticed.
*   **Presentation:** An acute, flaccid, ascending motor paralysis that closely resembles Landry-Guillain-Barré syndrome. It begins in the legs, ascends to the arms, and finally involves the neck.
*   **Complications:** Bulbar paralysis, dysarthria, [[dysphagia]], and ultimately death from respiratory failure.
*   **Management:** Prompt and complete recovery occurs if the tick is found and removed before the terminal respiratory stage is reached.

**3. Red Meat Allergy (Alpha-Gal Syndrome)**
Tick bites can induce an allergic sensitization to mammalian meat.
*   **Pathogenesis:** Sensitization to galactose-alpha-1,3-galactose (alpha-gal), an oligosaccharide found in the gastrointestinal tract of ticks like *Ixodes ricinus*.
*   **Clinical Features:** Patients develop delayed anaphylaxis, [[angioedema]], and [[urticaria]] hours after consuming mammalian red meat.

#### Tick-Borne Diseases and Vectors
Ticks are highly effective vectors. The risk of disease transmission generally increases with the duration of tick attachment. For example, in the United States, a tick must typically be attached for more than 24 hours to transmit [[Lyme disease]].

**Table: Major Ticks and Associated Pathogens**

| Tick Species | Common Name | Geographic Distribution | Diseases Transmitted |
| :--- | :--- | :--- | :--- |
| *Dermacentor andersoni* | Wood tick | Western USA | [[Rocky Mountain spotted fever]], [[Tularemia]], [[Ehrlichiosis]], Colorado tick fever |
| *Dermacentor variabilis* | Dog tick | Eastern USA | Rocky Mountain spotted fever, Tularemia |
| *Amblyomma americanum* | Lone star tick | Southern/Mid-Atlantic USA | Rocky Mountain spotted fever, Tularemia, human monocytic ehrlichiosis |
| *Rhipicephalus sanguineus* | Brown dog tick | Widespread | Rocky Mountain spotted fever, Tularemia, Boutonneuse fever |
| *Ixodes scapularis* / *Ixodes pacificus* | Deer tick | USA | Lyme disease, human granulocytic ehrlichiosis, [[Babesiosis]] |
| *Ixodes ricinus* / *Ixodes persulcatus* | Castor bean tick | Europe / Asia | Lyme disease, human granulocytic ehrlichiosis, Babesiosis |
| *Ornithodoros hermsi*, *turicata*, *parkeri* | Soft ticks | USA | Tick-borne relapsing fever |
| *Dermacentor marginatus* | Ornate sheep tick | Spain | Tick-borne lymphadenopathy |

*Mnemonic for diseases transmitted by Ixodes ticks:* 
**"Ixodes causes a LAB emergency"**
**L** - Lyme disease
**A** - Anaplasmosis (Human granulocytic ehrlichiosis)
**B** - Babesiosis

#### Prevention and Prophylaxis

**Environmental and Personal Measures:**
*   Use of insect repellents containing [[Insect Repellants|DEET]] (N,N-diethyl-3-methylbenzamide) or Picaridin (KBR 3023). These are highly effective against ticks.
*   Careful physical inspection for ticks after returning from outdoor activities in tick-infested areas. Particular attention must be paid to identifying nymphs, which are extremely small and can resemble a "freckle that moves".

**Post-Exposure Prophylaxis:**
*   Following a recognized tick bite by a partially engorged *Ixodes scapularis* in an area highly endemic for Lyme disease, a single prophylactic dose of [[doxycycline]] (200 mg) can be administered. This regimen has an 87% effectiveness rate in preventing Lyme disease.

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
