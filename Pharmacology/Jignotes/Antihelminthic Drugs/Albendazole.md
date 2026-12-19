---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1215
---

# Albendazole

### Overview of Albendazole
Albendazole is a broad-spectrum, synthetic benzimidazole derivative used extensively as a first-line antihelminthic agent. It is highly effective against both intestinal and tissue-residing helminths due to its excellent systemic distribution. 

### Mechanism of Action
*   **Target Binding:** Albendazole selectively binds to parasite beta-tubulin with high affinity (approximately 400 times more than to human tubulin). 
*   **Inhibition of Polymerization:** It inhibits microtubule polymerization and assembly within the parasite.
*   **Metabolic Disruption:** The loss of intracellular [[microtubules]] blocks glucose uptake and transport, leading to the depletion of [[glycogen]] stores. 
*   **Outcome:** Causes decreased ATP production, resulting in flaccid paralysis and gradual death of the helminth. The immobilized parasites are subsequently expelled in the feces.

> [!warning] Diagram Alert
> Flowchart illustrating Albendazole binding to beta-tubulin, inhibition of microtubule polymerization, glucose uptake blockade, and ultimate parasite death

### Pharmacokinetics
*   **Absorption:** Oral absorption is erratic and poor (~20%) due to extensive first-pass metabolism. 
    *   *Clinical Pearl:* Absorption is significantly enhanced (up to 5-fold) when administered with a **high-fat meal**. It is given on an empty stomach for intestinal worms but with fatty food for tissue-residing parasites.
*   **Metabolism:** Rapidly undergoes first-pass metabolism in the liver to form its primary active metabolite, albendazole sulfoxide. 
*   **Distribution:** Albendazole sulfoxide is widely distributed throughout body tissues and fluids. It effectively crosses the Blood-Brain Barrier and penetrates into hydatid cysts, giving it a distinct advantage over [[mebendazole]] for tissue-dwelling infections.
*   **Excretion:** The inactive metabolites are primarily excreted in the urine and bile.

### Clinical Indications & Dosage
Albendazole covers a wide spectrum of nematodes (roundworms) and cestodes (tapeworms).

#### 1. Intestinal Nematodes (Soil-Transmitted Helminths)
Highly effective as a single-dose treatment for mass deworming programs. 
*   **[[Ascariasis]]** (*[[Ascaris lumbricoides]]*)
*   **[[Enterobiasis]]** (Pinworm, *[[Enterobius vermicularis]]*)
*   **[[Hookworm infection]]** (*[[Hookworm Infection\|Necator americanus]]*, *[[Ancylostoma duodenale]]*)
*   **[[Trichuriasis]]** (Whipworm, *[[Trichuris trichiura]]*)

#### 2. Tissue-Residing Helminths (Nematodes & Cestodes)
Superior tissue penetration makes it the drug of choice for encysted or migrating larvae:
*   **[[Neurocysticercosis]]:** Caused by *[[Taenia solium]]* larvae in the CNS. Preferred over [[praziquantel]] due to shorter treatment duration, lower cost, and better efficacy. Usually co-administered with [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[dexamethasone]]) to suppress the inflammatory response to dying cysts.
*   **Cystic hydatid disease:** Caused by *[[Echinococcus granulosus]]*.
*   **Cutaneous larva migrans** & **[[Toxocariasis]]** (Visceral larva migrans).
*   **[[Strongyloidiasis]]** (*[[Strongyloides stercoralis]]*).

#### 3. Other Infections
*   Microsporidiosis (intestinal infections in AIDS patients).
*   *Capillaria philippinensis*.

| Condition | Typical Adult Dosage Regimen |
| :--- | :--- |
| **Intestinal Nematodes** (STH) | 400 mg single dose (Empty stomach) |
| **Strongyloidiasis** / **Tapeworms** | 400 mg twice daily for 3 days |
| **Neurocysticercosis** | 400 mg twice daily for 8–30 days (With fatty food) |
| **Hydatid disease** | 400 mg twice daily for 1–3 months |

*(Note: Pediatric dose is typically 15 mg/kg. Single dose for STH in children >2 years is the same as the adult dose; half dose for ages 1-2 years).*

### Adverse Effects
The side effect profile largely depends on the duration of therapy:

**Short-Course Therapy (1-3 days):**
Usually well-tolerated with mild and transient symptoms:
*   Mild gastrointestinal upset (nausea, vomiting, diarrhea, epigastric pain).
*   Headache and dizziness.

**Long-Course Therapy (Weeks to Months):**
Used in hydatid disease and neurocysticercosis, carrying a higher risk of systemic toxicity:
*   **Hepatotoxicity:** Elevated liver transaminases and jaundice.
*   **Hematological toxicity:** Bone marrow suppression leading to [[neutropenia]], [[agranulocytosis]], or pancytopenia. 
*   **Neurological:** Headache, vomiting, fever, and [[seizures]] (often an inflammatory reaction to dying parasites in the CNS rather than direct drug toxicity). 
*   **Dermatological:** [[Alopecia Areata|Alopecia]] (reversible hair loss).

### Contraindications & Precautions
*   **Pregnancy:** Albendazole is teratogenic and embryotoxic in animals. It is **contraindicated in pregnancy**. 
*   **Pediatrics:** Generally avoided in children under 2 years of age (unless strictly indicated under specific mass prevention protocols).
*   **Monitoring:** Regular monitoring of [[liver function tests]] (LFTs) and complete blood counts (CBC) is mandatory for patients on prolonged therapy (e.g., hydatid disease). 

> **Mnemonic for Albendazole Indications: "EAT C-H-A-I-N-S"**
> **E**nterobiasis (Pinworm)
> **A**scariasis (Roundworm)
> **T**richuriasis (Whipworm)
> **C**utaneous larva migrans
> **H**ookworm / **H**ydatid cyst
> **A**ncyclostoma (Hookworm)
> **I**ntestinal microsporidiosis
> **N**eurocysticercosis
> **S**trongyloidiasis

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
