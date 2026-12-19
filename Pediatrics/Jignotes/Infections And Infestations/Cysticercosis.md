---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 249
---

# Cysticercosis

### Etiology and Transmission
Cysticercosis is the most common parasitic infestation of the [[central nervous system]] and is caused by the encysted larval stage of the pork tapeworm, [[Taenia solium]]. 
*   **Transmission**: Humans acquire the infection via the **fecal-oral route** by ingesting food or water contaminated with tapeworm eggs from human feces, or through autoinfection. 
*   **Note**: Consuming undercooked pork containing cysticerci leads to intestinal tapeworm infestation (taeniasis), whereas ingesting the eggs leads to cysticercosis (the systemic dissemination of the larvae). 
*   Once ingested, the eggs hatch into larvae which cross the intestinal wall, enter the bloodstream, and seed various organs, primarily the brain, skeletal muscle, subcutaneous tissue, and eye. 

> [!warning] Diagram Alert
> flowchart showing the life cycle of taenia solium detailing both human taeniasis and cysticercosis transmission pathways

### Stages of Neurocysticercosis (NCC)
Parenchymal cysts typically localize at the gray-white matter junction where blood flow slows. The natural history of the parasite in the brain is divided into four distinct stages:
*Mnemonic to remember stages:* **V**iable **C**ysts **G**et **N**odular

1.  **Vesicular stage**: The parasite is alive and viable. There is minimal host inflammatory response, and the cyst fluid is clear. Lesions **do not** show contrast enhancement on neuroimaging.
2.  **Colloidal stage**: The parasite begins to die, triggering an intense host inflammatory response. The cyst fluid becomes turbid, and there is significant perifocal edema. The cyst wall shows thick ring enhancement on scans.
3.  **Granular-nodular stage**: The cyst continues to degenerate and retract into a nodule. This stage is highly epileptogenic and appears as a ring-enhancing lesion on [[Computed Tomographyscan|computed tomography]] (CT) or [[magnetic resonance imaging]] (MRI). 
4.  **Nodular-calcified stage**: The parasite is completely dead, and the lesion becomes an inactive calcified nodule. 

### Clinical Features
Manifestations depend heavily on the number, size, location, and stage of the cysts, as well as the host's immune response. Patients are usually older than 3 years of age.

*   **Parenchymal Disease**:
    *   **Focal seizures**: The most common presentation. Frequently presents as a single solitary cysticercus granuloma causing a simple partial seizure, often followed by a temporary post-ictal deficit (Todd paralysis).
    *   **Generalized epilepsy**: Can also occur depending on the location of the lesions.
*   **Extraparenchymal Disease**:
    *   Includes intraventricular cysts, spinal cysts, and ocular neurocysticercosis. 
    *   Can lead to life-threatening complications like obstructive [[hydrocephalus]], meningitis, and arachnoiditis.
*   **Cysticercal encephalitis**: A rare but severe manifestation characterized by massive [[cerebral edema]] resulting from an overwhelming inflammatory response to a brain studded with cysts. Presents with altered sensorium, raised intracranial pressure (ICP), and continuous seizures.

### Diagnosis
The diagnosis of [[neurocysticercosis]] relies on a combination of clinical features, neuroimaging, and serology.

#### 1. Neuroimaging (Mainstay of Diagnosis)
*   **Computed tomography (CT)** and **Magnetic resonance imaging (MRI)** are the investigations of choice.
*   **Classic Findings**: 
    *   Single or multiple ring-enhancing lesions with surrounding perifocal edema.
    *   A pathognomonic bright eccentric dot within the cyst representing the tapeworm head (scolex).
    *   **Starry sky appearance**: Seen when the brain is studded with multiple calcified cysticerci in the late inactive stage.

#### 2. Serology
*   **Enzyme-linked immunoelectrotransfer blot (EITB)**: Highly sensitive (100%) and specific for detecting multiple and extraparenchymal neurocysticercosis. However, it has poor diagnostic utility for single or isolated calcified lesions.
*   **[[Enzyme-linked immunosorbent assay]] (ELISA)**: May also be used to detect specific antibodies but is less reliable than EITB.

### Differential Diagnosis: Neurocysticercosis vs. Tuberculoma
Differentiating a solitary cysticercus granuloma from a tuberculoma is a common clinical challenge in endemic regions.

| Feature | Neurocysticercosis | Tuberculoma |
| :--- | :--- | :--- |
| **Size of lesion** | Usually < 20 mm | Usually > 20 mm |
| **Location** | Superficially at gray-white matter junction | Deep in the base of brain or posterior fossa |
| **Shape/Outline** | Round and regular | Lobulated, irregular, or conglomerate lesions |
| **Edema & Mass Effect** | Mild to moderate; rarely shifts midline | Marked edema causing midline shift |
| **Clinical Progression** | Often presents as a single seizure, stable | Progressive focal neurological deficits |
| **MR Spectroscopy** | Amino acid peak, absent lactate | Shows a **lactate peak** and Choline/Creatine ratio > 1 |
| **Signs of Raised intracranial pressure** | Usually absent (unless intraventricular/encephalitic) | Commonly present |

### Management
The management of neurocysticercosis involves controlling seizures, eradicating the parasite, and managing inflammation.

#### 1. Symptomatic Therapy (First-line)
*   **Anti-epileptic drugs (AEDs)**: Essential for controlling focal seizures or generalized epilepsy. They are usually administered for at least 6 months and continued until the lesions completely resolve or calcify on follow-up imaging.
*   *Note*: Active solitary parenchymal lesions often resolve spontaneously over time, and AED therapy alone may be sufficient for a 6-month period.

#### 2. Specific Cysticidal Therapy
Indicated for persistent, enlarging, or multiple viable cysts.
*   **[[Albendazole]]**: The drug of choice. Administered orally at **15–20 mg/kg/day** in two divided doses for **10 to 28 days**. 
*   **[[Praziquantel]]**: Can be added as a dual therapy alongside Albendazole if there are more than 2 viable cysts.
*   **Contraindications to Cysticidal Therapy**: 
    *   **Ocular neurocysticercosis**: Destruction of the cyst can trigger an intense inflammatory response leading to irreversible blindness. 
    *   **Cysticercal encephalitis**: Cysticidal drugs will massively exacerbate cerebral edema and can precipitate fatal brain herniation.

#### 3. Anti-inflammatory Therapy
*   **Corticosteroids**: A short course (e.g., 5 days) of steroids (like [[Dexamethasone]] or [[Prednisolone]]) should be co-administered with cysticidal drugs. This ameliorates the intense host inflammatory response and edema caused by the dying parasites, preventing an acute worsening of neurological symptoms.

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
