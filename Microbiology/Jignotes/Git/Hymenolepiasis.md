---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 521
---

# Hymenolepiasis

**Hymenolepiasis** is an intestinal parasitic infection caused primarily by two species of cestodes (tapeworms): ***[[Hymenolepis nana]]*** and ***[[Hymenolepis diminuta]]***. 

### 1. Hymenolepis nana (Dwarf Tapeworm)
*H. nana* is the smallest cestode infecting humans. The name is derived from its morphology: *Hymen* (membrane), *lepis* (covering), and *nana* (small size). 

#### Morphology
*   **Adult Worm**: It is the smallest human tapeworm. 
*   **Egg**: 
    *   It is the **only cestode egg that is not stained by bile** (appears colorless in a saline mount).
    *   Possesses two membranes: an outer egg shell and an inner embryophore.
    *   Contains an oncosphere equipped with six hooklets.
    *   **Polar filaments**: Both poles of the embryophore are thickened, from which four to eight polar filaments emerge to fill the space between the two membranes alongside yolk granules.
*   **Larva**: The larval form is known as a **cysticercoid**.

> [!warning] Diagram Alert
> Morphology of Hymenolepis nana egg showing the oncosphere, six hooklets, and characteristic polar filaments arising from the embryophore

#### Life Cycle
*H. nana* is unique among tapeworms because its life cycle can be completed in a single host.
*   **Hosts**: 
    *   *Direct Cycle (Most common)*: Involves only one host (humans). 
    *   *Indirect Cycle*: Can optionally involve an intermediate host (e.g., insects like fleas or beetles).
*   **Transmission Modes**:
    *   Ingestion of embryonated eggs (direct cycle).
    *   Ingestion of infected insects containing cysticercoid larvae (indirect cycle).
    *   **Autoinfection**: Internal hatching of eggs in the gut leads to hyperinfection, making it a persistent disease.

> [!warning] Diagram Alert
> Life cycle of Hymenolepis nana depicting both the direct human-to-human transmission and the optional indirect cycle involving an insect vector

#### Pathogenesis and Clinical Features
*   **Mild Infection**: The vast majority of cases are completely asymptomatic.
*   **Heavy Infection**: Associated with a high worm burden (exceeding 1000–2000 worms), often due to autoinfection.
*   **Symptoms**: Patients develop non-specific gastrointestinal and systemic symptoms, including:
    *   Anorexia
    *   Abdominal pain
    *   [[Acute Diarrhoeal Diseases|Diarrhea]]
    *   Headache
    *   Dizziness

#### Laboratory Diagnosis
*   **[[Viral Gastroenteritis#Stool Examination|Stool examination]]**: Detection of the characteristic non-bile stained eggs with polar filaments lying between the shell membranes.
*   **Complete Blood Count**: May reveal [[Pulmonary Eosinophilia|eosinophilia]] (5% or more).

#### Treatment
*   **[[Praziquantel]]** (Drug of Choice): Administered as a single dose (25 mg/kg). It is highly effective because it acts against both the adult worms and the cysticercoid larvae situated in the intestinal villi.
*   **[[Nitazoxanide]]**: Can be used as an alternative therapy (500 mg bid for 3 days).

#### Prevention
*   Improvement of personal hygiene and community sanitation.
*   Mass chemotherapy in epidemic settings.

---

### 2. Hymenolepis diminuta (Rat Tapeworm)
*H. diminuta* is primarily a parasite of rats and mice, but it can accidentally infect humans.

#### Key Characteristics
*   **Epidemiology**: Human infection is extremely rare (less than 500 cases reported globally), with sporadic cases in countries like India, Japan, and Italy.
*   **Life Cycle**: Strictly requires an intermediate host (such as lepidopterans, myriapods, and beetles) to complete its life cycle. It **does not** have a direct life cycle.
*   **Transmission**: Acquired through the accidental ingestion of infected insects (e.g., in contaminated grains or cereals) harboring the cysticercoid larva.

---

### 3. Comparison: *H. nana* vs. *H. diminuta*

| Feature | *Hymenolepis nana* | *Hymenolepis diminuta* |
| :--- | :--- | :--- |
| **Common Name** | Dwarf tapeworm | Rat tapeworm |
| **Definitive Host** | Humans | Rats, mice (Humans accidentally) |
| **Intermediate Host** | Not strictly required (can use insects) | Always required (insects: fleas, beetles) |
| **Direct Life Cycle** | Present | Absent |
| **Autoinfection** | Present | Absent |
| **Egg Morphology** | Has polar filaments | Lacks polar filaments |
| **Human Infection Rate** | Common | Very rare |

---

### 4. Mnemonic for *Hymenolepis nana*

To remember the high-yield exam points for *H. nana*, use the mnemonic **NANA**:

*   **N** - **N**on-bile stained eggs (colorless)
*   **A** - **A**utoinfection occurs (leading to heavy worm burdens)
*   **N** - **N**o intermediate host required (direct life cycle)
*   **A** - **A**ntiparasitic of choice is Praziquantel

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
