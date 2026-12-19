---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 572
---

# Beta-hemolytic streptococcal Infections

### Beta-Hemolytic Streptococcal Skin and Soft Tissue Infections (SSTIs)

#### Overview of Pathogens
Skin and soft tissue infections (SSTIs) are primarily caused by beta-hemolytic streptococci, which produce a clear, colorless zone of complete red blood cell lysis on blood agar. The two major groups implicated in SSTIs are:
*   **Group A Streptococcus (GAS)**: Primarily [[Streptococcus pyogenes]]. It is the most common cause of suppurative skin infections and severe necrotizing diseases.
*   **Group B Streptococcus (GBS)**: Primarily [[Streptococcus agalactiae]]. It is a notable cause of [[cellulitis]] and soft tissue infections, particularly associated with infected diabetic skin ulcers.

> [!warning] Diagram Alert
> Cross-section of the skin showing the depth of infection for different streptococcal SSTIs (Impetigo in the epidermis, Erysipelas in the superficial dermis, Cellulitis in the subcutaneous tissue, and Necrotizing fasciitis in the deep fascia)

#### Clinical Spectrum of Infections

**1. Superficial Infections**
*   **[[Impetigo]] (Pyoderma)**: Highly contagious superficial infection typically affecting children. It presents on the face (nose and mouth) and legs. Lesions begin as red papules, evolve into vesicles and pustules, and eventually rupture to form characteristic painless, honey-colored crusts.
*   **[[Erysipelas]]**: An acute infection of the superficial skin and lymphatics. It presents as a fiery red, advancing erythema with well-defined margins. The affected skin often takes on a typical "peau d'orange" (orange peel) appearance. It commonly affects the malar area of the face and the lower limbs.

**2. Deep Soft Tissue Infections**
*   **Cellulitis**: An acute, rapidly spreading inflammation of the deeper subcutaneous tissues. It presents with local erythema, warmth, swelling, and pain.
*   **Streptococcal myositis**: Purulent infection localizing in the muscle layers.

**3. Severe/Life-Threatening Infections**
*   **[[Necrotizing fasciitis]]**: Also known as hemolytic streptococcal gangrene. It is a rapidly spreading infection of the superficial and/or deep fascia that invades underlying muscles. 
    *   **Presentation**: Acute and rapid onset marked by severe pain that is out of proportion to the minimal initial erythema. Patients quickly become toxic, developing high fever and chills.
    *   **Etiology**: Streptococcus pyogenes (GAS) accounts for nearly 60% of cases. Serotypes with M protein types 1 and 3 are frequently implicated because they produce potent Streptococcal pyrogenic exotoxins.
*   **Streptococcal toxic shock syndrome**: Often a complication of deep infections like necrotizing fasciitis, presenting with hypotension and multisystem organ failure.

> **Mnemonic for Streptococcal SSTIs Depth:** 
> **I**nfections **E**verywhere **C**ause **N**ecrosis
> *   **I**mpetigo (Superficial/Epidermis)
> *   **E**rysipelas (Dermis)
> *   **C**ellulitis (Subcutaneous)
> *   **N**ecrotizing fasciitis (Fascia/Muscle)

#### Virulence Factors Facilitating SSTIs
Streptococcus pyogenes expresses multiple virulence factors that aid in tissue invasion and immune evasion,,:
*   **M protein**: The principal virulence factor anchored in the cell wall. It is highly anti-phagocytic.
*   **Hyaluronidase**: Known as the "spreading factor," it breaks down [[hyaluronic acid]] in connective tissues, allowing the bacteria to spread rapidly through tissue planes.
*   **Streptokinase (Fibrinolysin)**: Catalyzes the conversion of plasminogen to plasmin, dissolving fibrin clots and aiding the rapid spread of the organism.
*   **Streptodornase (DNase)**: Depolymerizes DNA present in pus, reducing viscosity and protecting the bacteria from neutrophil extracellular traps (NETs).
*   **Streptococcal pyrogenic exotoxin**: Superantigens that non-specifically stimulate massive T-cell activation and cytokine release, leading to Streptococcal toxic shock syndrome.

#### Laboratory Diagnosis
*   **Specimen Collection**: Depending on the lesion, specimens include pus swab, wound swab, tissue aspirates, or blood (if bacteremia is suspected).
*   **Direct Microscopy**: Gram stain of pus reveals polymorphonuclear leukocytes (pus cells) and gram-positive cocci arranged in short or long chains.
*   **Culture**: Specimens are inoculated onto blood agar and incubated at 37°C with 5-10% CO2. 
    *   *S. pyogenes* forms small (0.5-1 mm), pinpoint, semitransparent colonies surrounded by a wide zone of beta-hemolysis (caused by oxygen-stable Streptolysin S).

##### Differentiation of Beta-Hemolytic Streptococci

| Feature | Streptococcus pyogenes (Group A) | Streptococcus agalactiae (Group B) |
| :--- | :--- | :--- |
| **Hemolysis on Blood Agar** | Wide zone of beta-hemolysis | Narrow zone of beta-hemolysis |
| **[[Bacitracin]] Susceptibility** | Sensitive | Resistant |
| **[[CAMP test and Reverse CAMP test#CAMP Test\|CAMP test]]** | Negative | Positive (Arrowhead enhanced hemolysis) |
| **Pyrrolidonyl arylamidase (PYR)** | Positive | Negative |
| **Key SSTI Associations** | Impetigo, Erysipelas, Necrotizing fasciitis | Diabetic skin ulcers, Cellulitis |

#### Treatment and Management
*   **Medical Therapy**: 
    *   **Drug of choice**: [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] remains the gold standard, as Streptococcus pyogenes has not acquired resistance to it. 
    *   **Toxin-mediated/Severe infections**: For cases like necrotizing fasciitis or [[toxic shock syndrome]], [[Clindamycin]] is added to Penicillin G to shut down bacterial toxin production.
    *   **Penicillin allergy**: For patients allergic to penicillin, a macrolide antibiotic such as [[Erythromycin]], [[Azithromycin]], or [[Clarithromycin]] is the preferred alternative.
*   **Surgical Management**: 
    *   Conditions like necrotizing fasciitis and streptococcal myositis represent surgical emergencies. Prompt surgical exploration, drainage, and extensive debridement of necrotic tissue are mandatory alongside aggressive antibiotic therapy.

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
