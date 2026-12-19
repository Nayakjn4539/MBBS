---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 606
---

### Acute Bacterial Conjunctivitis

Acute bacterial conjunctivitis (commonly referred to as "pink eye") is an inflammatory condition of the conjunctiva characterized by a purulent or watery discharge and the formation of crusts on the eyelashes. While viral infections are a common cause of conjunctivitis, bacterial etiologies require prompt identification and targeted antimicrobial therapy to prevent severe complications such as corneal scarring and [[blindness]]. 

> [!warning] Diagram Alert
> Anatomy of the human eye showing conjunctival inflammation, engorged blood vessels, and purulent discharge characteristic of acute bacterial conjunctivitis

#### Common Etiological Agents
Several bacterial pathogens are responsible for causing acute bacterial conjunctivitis and related ocular infections:
1. **Haemophilus influenzae biotype aegyptius** (also known as Koch-Weeks bacillus or *Haemophilus aegyptius*)
2. **[[Neisseria gonorrhoeae]]**
3. **[[Chlamydia trachomatis]]** (Serotypes D-K)
4. **Streptococcus pneumoniae**
5. **[[Staphylococcus aureus]]**
6. **[[Streptococcus pyogenes]]**
7. **[[Pseudomonas aeruginosa]]**

> **Mnemonic:** To remember the major bacterial causes of conjunctivitis, use **CHoPS**:
> **C**hlamydia trachomatis
> **H**aemophilus aegyptius
> **P**neumococcus (*Streptococcus pneumoniae*) / **P**seudomonas
> **S**taphylococcus aureus / **S**treptococcus pyogenes

#### Specific Clinical Syndromes

##### 1. Egyptian Ophthalmia (Contagious Pink Eye)
*   **Pathogen:** *Haemophilus aegyptius* (*Haemophilus influenzae biotype aegyptius*).
*   **Clinical Features:** Highly contagious, purulent form of [[conjunctivitis]].
*   **Complication - Brazilian purpuric fever:** A fulminant and life-threatening condition that can follow the conjunctival infection. It is characterized by high fever, vomiting, purpura, petechiae, hypotension, [[Sepsis|septicemia]], and [[septic shock]]. 

##### 2. Ophthalmia Neonatorum
*   **Pathogens:** *Neisseria gonorrhoeae* and *Chlamydia trachomatis*.
*   **Clinical Features:** An acute, purulent conjunctivitis acquired by infants during passage through an infected birth canal. Over 50% of infants born to women with genital *Chlamydia trachomatis* (serotypes D-K) infections will contract symptomatic infection.
*   **Complications:** If left untreated, the severe inflammation can lead to permanent scarring of the [[cornea]] or conjunctiva, potentially culminating in blindness. *Chlamydia trachomatis* may also progress to infant pneumonia syndrome in approximately 10% of infected neonates.

##### 3. Inclusion Conjunctivitis 
*   **Pathogen:** *Chlamydia trachomatis* (Serotypes D-K).
*   **Clinical Features:** Can affect both newborns and adults. It is named for the characteristic [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] seen in infected conjunctival epithelial cells.

##### 4. Trachoma
*   **Pathogen:** *Chlamydia trachomatis* (Serotypes A, B, Ba, and C).
*   **Clinical Features:** While initially presenting as a chronic keratoconjunctivitis, repeated or persistent infections over years cause an intense inflammatory response. 
*   **Complications:** Leads to severe scarring, distortion of the eyelids, and permanent opacities of the cornea, frequently resulting in blindness. It is transmitted by personal contact (e.g., eye-to-eye via droplets, contaminated hands, or flies).

#### Laboratory Diagnosis

Accurate diagnosis is critical, particularly for distinguishing bacterial causes from viral causes or allergies, and for guiding specific antimicrobial therapy. 

| Diagnostic Method | Application & Findings |
| :--- | :--- |
| **[[Bacillus Anthracis#Specimen Collection\|Specimen Collection]]** | Conjunctival swabs are taken from the lower conjunctiva (for [[ophthalmia neonatorum]]) or upper conjunctiva (for [[trachoma]]). |
| **[[Carcinoma of Oral Cavity and Tongue#Microscopy\|Microscopy]] & Gram Stain** | Demonstrates polymorphonuclear leukocytes (pus cells). Identifies bacterial morphology, e.g., intracellular gram-negative diplococci for *Neisseria gonorrhoeae* or pleomorphic gram-negative coccobacilli for *Haemophilus* species. |
| **Special Stains** | *Chlamydia trachomatis* lacks typical peptidoglycan and stains poorly with Gram stain. Instead, iodine stain (shows glycogen-like matrix in inclusions) or rapid Giemsa/Wright's stains are utilized to visualize inclusion bodies. |
| **Direct Immunofluorescence** | Highly sensitive technique using fluorescently labeled monoclonal antibodies to detect specific antigens directly in the conjunctival smear (especially useful for *Chlamydia trachomatis*). |
| **Bacterial Culture** | Fastidious organisms like *Haemophilus aegyptius* and *Neisseria gonorrhoeae* require enriched media such as Chocolate agar (which provides necessary X and V growth factors) incubated in 5-10% CO2. |

#### Treatment Principles

Management depends on the exact bacterial etiology isolated:
*   **General Bacterial Conjunctivitis:** Often managed with topical broad-spectrum antibiotic drops or ointments.
*   **Gonococcal Conjunctivitis / Ophthalmia Neonatorum:** Requires systemic therapy, generally using a third-generation cephalosporin such as [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]].
*   **Chlamydial Infections:** Due to the intracellular nature of the pathogen, macrolides like [[Erythromycin]] or [[Azithromycin]], or tetracyclines like [[Doxycycline]] (in adults), are highly effective. 
*   **Brazilian Purpuric Fever:** Responds to a combination of [[Ampicillin]] and [[Chloramphenicol]].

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
