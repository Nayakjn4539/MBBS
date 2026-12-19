---
status: pending
tags: []
subject: Dermatology
topic: Arthropod Bites
up: 101
---


# Fleas (Order Siphonaptera)

Fleas are wingless, blood-sucking parasites belonging to the order Siphonaptera that infest mostly warm-blooded animals. They are characterized by highly developed legs adapted for jumping. Beyond causing highly pruritic local cutaneous reactions, they serve as critical vectors for numerous severe systemic infectious diseases. 

### Common Flea Species Affecting Humans
While many fleas are host-specific, several species commonly attack humans when their primary hosts are unavailable. 

*   **Cat flea** (*Ctenocephalides felis*)
*   **Dog flea** (*Ctenocephalides canis*)
*   **Human flea** (*Pulex irritans*)
*   **Oriental rat flea** (*[[Plague|Xenopsylla cheopis]]*)
*   **Stick-tight flea** (*Echidnophaga gallinacea*)
*   **Mouse flea** (*Leptopsylla segnis*)
*   **Chicken flea** (*Ceratophyllus gallinae*)
*   **Sand flea** (*Tunga penetrans*)

---

## Pulicosis (Flea Bites)

Pulicosis refers to the cutaneous reaction resulting from the bite of a flea. 

### Clinical Features
*   **Morphology:** Presents as discrete, intensely pruritic, erythematous papules or wheals, often topped with a central hemorrhagic punctum or vesicle.
*   **Configuration:** Typically clustered in groups or aligned in a linear pattern, classically described as the **"breakfast-lunch-and-dinner sign"** (a pattern shared with other arthropods like bedbugs).
*   **Distribution:** Usually concentrated on the lower extremities (ankles and lower legs) or areas where clothing fits tightly (waistbands), reflecting the jumping height of the flea.

### Complications & Management
*   **Complications:** Intense scratching frequently leads to excoriations and secondary bacterial infection (e.g., [[impetigo]], [[ecthyma]]).
*   **Treatment:** 
    *   Symptomatic relief using Corticosteroids and oral antihistamines to control pruritus.
    *   Topical or systemic antibiotics if secondary infection is present.
    *   Environmental eradication involving [[insecticides]] and insect growth regulators for infested pets, homes, and yards.

> [!warning] Diagram Alert
> Classic "breakfast-lunch-and-dinner" linear bite pattern of erythematous papules on a human lower leg

---

## Tungiasis (Sand Flea Infestation)

Tungiasis is a localized, highly inflammatory epidermal parasitic skin disease caused by the burrowing of the pregnant female sand flea (*Tunga penetrans*), also known as the chigoe, nigua, or jigger.

### Epidemiology
*   Endemic in tropical and subtropical regions including the Caribbean, equatorial Africa, Central and South America, India, and Pakistan.

### Pathogenesis & Clinical Presentation
*   **Mechanism:** The impregnated female flea burrows head-first into the stratum corneum, usually on the feet. It feeds on host blood and engorges with eggs to the size of a pea over 1 to 2 weeks. The eggs are then extruded into the environment through a small opening in the skin.
*   **Morphology:** Presents as a firm, painful, white or yellowish nodule with a distinct **black central punctum**. The black dot represents the posterior abdomen and excretory/respiratory opening of the flea.
*   **Sites of Predilection:** Predominantly occurs on the feet—especially under the toenails, between the toes, and on the soles.
*   **Symptoms:** Extreme pain and intense pruritus.

### Complications & Treatment
*   **Complications:** Heavy infestations can lead to severe ulceration, [[gangrene]], autoamputation of digits, [[Microbiology/Jignotes/Cns/Tetanus|Tetanus]], and sepsis. 
*   **Treatment:**
    *   **Surgical enucleation**: Intact removal of the flea using a sterile needle or scalpel under local anesthesia. Care must be taken not to rupture the flea to prevent severe inflammatory reactions.
    *   Topical or systemic antibiotics for secondary bacterial infection.
    *   Ensure up-to-date **tetanus prophylaxis**.
*   **Prevention:** Wearing closed-toe shoes; treating infested soil with insecticides.

> [!warning] Diagram Alert
> Illustration of Tunga penetrans burrowing into the stratum corneum of the foot, highlighting the white nodule and the black central punctum open to the skin surface

---

## Fleas as Vectors of Disease

Fleas are intermediate hosts and vectors for several major human pathogens. 

### Key Flea-Borne Diseases
| Disease | Causative Pathogen | Principal Flea Vector |
| :--- | :--- | :--- |
| **Plague** (Bubonic, Septicemic) | *[[Yersinia pestis]]* | *Xenopsylla cheopis*, *Xenopsylla braziliensis*, *Diamanus montanus* (squirrel flea) |
| **[[Endemic Typhus]]** (Murine Typhus) | *Rickettsia typhi*, *Rickettsia felis* | *Xenopsylla cheopis*, *Ctenocephalides felis* |
| **Cat-Scratch Disease** / [[Bartonella Henselae\|Bacillary Angiomatosis]] | *[[Bartonella henselae]]* | *Ctenocephalides felis* (Cat flea feces inoculated into scratches) |
| **[[Tularemia]]** | *[[Francisella tularensis]]* | *Diamanus montanus* (among other arthropods) |
| **Tapeworm Infestation** | *Dipylidium caninum* (Dog tapeworm), *[[Hymenolepis diminuta]]* (Rat tapeworm) | *Ctenocephalides felis*, *Ctenocephalides canis*, *Xenopsylla cheopis* |

*Note: Fleas are also implicated in the transmission of [[brucellosis]], melioidosis, and erysipeloid.*

> **Mnemonic for Flea-Borne Illnesses:**
> **"My Pet Cat Brings Tiny, Extra Pests"**
> *   **M** = Melioidosis
> *   **P** = Plague / Pulicosis
> *   **C** = Cat-scratch disease
> *   **B** = Brucellosis
> *   **T** = Tapeworms / Tularemia
> *   **E** = Endemic typhus / Erysipeloid
> *   **P** = Pulicosis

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
