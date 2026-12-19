---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 539
---

# Clonorchiasis

[[Clonorchis sinensis]], commonly known as the Chinese liver fluke or Oriental liver fluke, belongs to the class of Trematodes (flukes). It is a clinically significant hepatic trematode that establishes infection within the bile duct of humans and other fish-eating mammals.

### Epidemiology and Transmission
*   **Endemicity**: Highly endemic in Far East Asian regions, notably China, Japan, Korea, and Taiwan.
*   **Transmission**: Humans acquire the infection through the ingestion of raw, pickled, or undercooked fresh water fish harboring the infective larval stage known as metacercariae.
*   **Hosts**: The parasite's complex life cycle requires three distinct hosts:
    *   *Definitive Host*: Man (harbors the sexually mature adult flukes).
    *   *First Intermediate Host*: A fresh water snail.
    *   *Second Intermediate Host*: A fresh water fish (usually of the family Cyprinidae).

### Morphology
*   **Adult Worm**: Like other trematodes, the adult is an unsegmented, flat, leaf-like worm.
*   **Egg**: The adult fluke produces distinct operculated eggs that are subsequently passed in the host's feces. 

> [!warning] Diagram Alert
> morphology of the leaf-like adult Clonorchis sinensis fluke and its characteristic operculated egg

### Life Cycle
| Stage | Location | Event |
| :--- | :--- | :--- |
| **Infection** | Human Intestine | The definitive host ingests raw/undercooked fish infected with encysted metacercariae. |
| **Migration & Maturation** | Bile duct | The metacercariae excyst in the gut and migrate into the liver, maturing into adult flukes within the biliary tract. |
| **Egg Excretion** | Feces | The adult worms reside in the biliary system and produce operculated eggs, which are passed into the environment via stool. |
| **Development in Snail** | Fresh water | Eggs are ingested by the first intermediate host (snail), where larval forms multiply and eventually release free-swimming cercariae. |
| **Encystment** | Fish | Cercariae penetrate the second intermediate host (fish) and encyst in its muscular tissue as infective metacercariae. |

### Pathogenesis & Clinical Features
The severity of clonorchiasis relies heavily on the worm burden and the chronicity of the infection.
*   **Light Infection**: Usually asymptomatic and may go unnoticed.
*   **Heavy/Chronic Infection**:
    *   **Biliary Obstruction**: The adult flukes cause mechanical obstruction of the bile duct and release toxins that inflict severe local irritation.
    *   **Inflammatory Response**: This leads to cholangitis, marked dilatation of the biliary tree, and subsequent bile retention. 
    *   **Histopathology**: Tissue biopsies show notable ductal epithelial hyperplasia, periductal inflammation, and fibrosis.

### Complications
*   **[[Cholangiocarcinoma]]**: Chronic irritation and adenomatous hyperplasia of the bile duct epithelium over long periods serve as major risk factors for the development of cholangiocarcinoma (bile duct carcinoma). 
*   Advanced age (60–80 years) and pre-existing primary sclerosing cholangitis are additional risk factors for malignancy in these patients.

**Mnemonic for Clonorchis infection**: **"The 4 C's"**
*   **C**lonorchis sinensis
*   **C**onsumption of raw freshwater fish
*   **C**holangitis & **C**holangiocarcinoma
*   **C**ure with Praziquantel

### Laboratory Diagnosis
*   **Stool Microscopy**: Diagnosis relies primarily on the microscopic detection of the characteristic operculated eggs in the feces. When the worm burden is low, stool concentration techniques (specifically sedimentation methods) are highly recommended to increase sensitivity, whereas floatation methods are generally ineffective.
*   **Imaging**: Cholangiography is an incredibly useful imaging modality to detect the exact site of the lesion and to evaluate the extent of obstruction in the biliary tract.

### Treatment
*   **Drug of Choice**: [[Praziquantel]] is the primary and highly effective anthelmintic therapy. It is administered at a dosage of 25 mg/kg, given in three separate doses over 1 day.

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
