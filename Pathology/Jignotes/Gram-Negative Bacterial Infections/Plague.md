---
status: pending
tags: []
subject: Pathology
topic: Gram-Negative Bacterial Infections
up: 283
---

# Plague

**Etiology and Epidemiology**
Plague is an invasive, frequently fatal zoonotic infection caused by [[Yersinia pestis]], a Gram-negative facultative intracellular bacterium with a characteristic coccobacillus morphology. Historically known as the "Black Death" responsible for massive pandemics, it remains endemic in regions such as Africa, parts of Asia, the former Soviet Union, and the Americas (particularly among wild rodents in the rural western United States). 

**Transmission**
*   **Vector-borne**: Transmitted primarily from rodents (rats, squirrels, rabbits) to humans via flea bites.
*   **Airborne**: Spread from human-to-human or animal-to-human via inhalation of aerosols (respiratory droplets), resulting in highly contagious [[pneumonic plague]].

> [!warning] Diagram Alert
> Life cycle and transmission pathways of Yersinia pestis involving rodent reservoirs, flea vectors, and human hosts

---

### Pathogenesis
The virulence of Yersinia pestis is dependent on its ability to evade [[Phagocytosis|phagocytosis]] and suppress the [[Listeriosis#Host Immune Response|host immune response]]. 

*   **Flea Cycle**: The bacterium exhibits two growth phases within the flea. In the early phase, bacteria aggregate in the proventriculus. In the late phase, they form a biofilm that completely obstructs the gut. A starving flea will then bite a host, regurgitating the infectious bacteria into the bite wound.
*   **Host Cycle**: Upon entering the human host, gene regulation shifts in response to the new environment. The bacteria migrate to lymphoid tissues where they multiply profusely.
*   **Virulence Factors**: 
    *   **Yop virulon**: A plasmid-borne complex of genes that encodes a hollow, syringe-like type III secretion system projecting from the bacterial surface.
    *   **Yersinia outercoat proteins (Yops)**: Injected directly into host cells via the secretion system to cripple host defenses.
        *   *YopE, YopH, and YopT*: Inactivate molecules necessary for actin polymerization, thereby effectively blocking phagocytosis.
        *   *YopJ*: Inhibits signaling pathways activated by lipopolysaccharide (LPS), halting the production of inflammatory cytokines.
    *   **Pesticin** and **lipopolysaccharide endotoxin**: Contribute to local and systemic tissue damage.

> [!warning] Diagram Alert
> Mechanism of the Type III secretion system of Yersinia pestis injecting Yops into a target host macrophage

---

### General Morphological Hallmarks
Regardless of the specific clinical syndrome, tissue reactions to Yersinia pestis share several distinctive pathological features:
*   Massive proliferation of the organisms within the tissues.
*   Early development of protein-rich and polysaccharide-rich effusions containing very few inflammatory cells.
*   Extensive [[tissue necrosis]] and blood vessel necrosis accompanied by hemorrhage, [[thrombosis]], and marked tissue swelling.
*   Neutrophilic infiltrates accumulating predominantly at the periphery of necrotic areas as the healing process attempts to begin.

---

### Clinical and Pathological Forms

> **Mnemonic:** To remember the major forms of plague, think **B-P-S-T** (Best Plague Survives Time):
> **B**ubonic, **P**neumonic, **S**epticemic, **T**yphoidal.

#### 1. Bubonic Plague
The most common presentation, typically resulting from a flea bite.
*   **Gross Pathology**: Begins as a small pustule or ulcer on the legs at the inoculation site. The draining regional lymph nodes enlarge dramatically within a few days to form buboes (several centimeters in diameter). These nodes become soft, pulpy, and plum-colored, and may ultimately undergo [[infarction]] or rupture through the skin to form discharging sinuses. 
*   **Microscopy**: Characterized by effaced lymph node architecture due to widespread necrosis. Shows multiple necrotizing granulomas, a classic mononuclear inflammatory response, and masses of proliferating bacilli within the lymph node sinusoids, surrounded by adjacent [[cellulitis]].

#### 2. Pneumonic Plague
A highly lethal form resulting from aerosol exposure or hematogenous spread to the lungs.
*   **Gross Pathology**: Presents as a severe, confluent, hemorrhagic, and necrotizing bronchopneumonia, frequently accompanied by fibrinous pleuritis. 
*   **Microscopy**: Features prominent necrosis of alveolar walls, intense hyperaemia, and diffuse alveolar hemorrhages. The alveolar spaces are packed with numerous bacilli and a mononuclear response, characteristically lacking a robust neutrophilic presence. 

#### 3. Septicemic Plague
A progressive, fulminant bacteremia occurring without apparent regional lymphadenitis.
*   **Pathology**: Results in disseminated foci of necrosis across multiple [[lymph nodes]] and organs rich in mononuclear phagocytes (e.g., spleen, liver). 
*   **Complications**: Rapidly induces disseminated intravascular coagulation (DIC), manifesting as widespread hemorrhages, microthrombi, and gangrene of the extremities (giving rise to the historical name "Black Death").

#### 4. Typhoidal Plague
A less common variant that lacks regional lymph node enlargement.
*   **Pathology**: Exhibits necrotic foci in visceral lymphoid tissue and parenchymal organs. Clinically presents with systemic and gastrointestinal manifestations, including severe [[Epidemiology & control of acute diarrheal disease\|diarrhea]] and [[Chronic abdominal pain|abdominal pain]].

---

### Laboratory Diagnosis
Due to the aggressive nature of the disease, prompt diagnosis is critical. 
*   **Samples**: Methods for detection of bacteraemia, culture of lymph node aspirate (bubo aspirates), and sputum culture (in cases of pneumonic plague).
*   **Microscopy**: Gram stain or Giemsa stain will reveal small, bipolar-staining Gram-negative coccobacilli (often described as having a "safety pin" appearance).
*   **Direct Identification**: Rapid identification of the organism in tissues is possible using fluorescence antisera methods or [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) assays targeting specific genetic material.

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
