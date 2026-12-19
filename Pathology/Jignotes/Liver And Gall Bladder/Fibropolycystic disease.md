---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 647
---

# Fibropolycystic disease

### Fibropolycystic Disease of the Liver

*Please note: The detailed classification and specific features of the fibropolycystic disease spectrum are absent from the provided source texts. The comprehensive details below are drawn from external medical pathology knowledge and should be independently verified. The provided source material does confirm that fibrocystic disease of the biliary tree is a known precursor for [[cholangiocarcinoma]] and describes simple cysts and congenital hepatic fibrosis.*

**Definition and Pathogenesis**
Fibropolycystic disease represents a heterogeneous group of congenital malformations affecting the biliary tree. These lesions result from abnormal development and incomplete involution of the embryonic ductal plate (a phenomenon known as ductal plate malformation). 

**Spectrum of Fibropolycystic Diseases**
This category encompasses a continuous spectrum of conditions that can occur independently or concurrently within the same patient. 

#### 1. Von Meyenburg Complexes (Bile Duct Hamartomas)
*   **Gross Morphology:** Present as small (usually < 0.5 cm), multiple, grey-white well-circumscribed nodules scattered on the capsular surface or within the liver parenchyma.
*   **Microscopy:** Composed of a focal, disorganized collection of dilated, irregular bile ducts lined by bland cuboidal epithelium. These are set within a dense, hyalinized fibrous stroma. The lumina frequently contain inspissated [[bile]].
*   **Clinical Significance:** Almost always asymptomatic and found incidentally during surgery or autopsy. It is critical not to confuse these benign lesions with metastatic carcinoma or microabscesses on imaging or gross inspection.

#### 2. Simple Cysts (Non-Parasitic)
*   **Gross Morphology:** Solitary, non-parasitic cysts seen more frequently in middle-aged women. They can grow very large (up to 20 cm in diameter), typically lying underneath Glisson's capsule and filled with clear, serous fluid.
*   **Microscopy:** The cyst wall is composed of compact fibrous tissue and is lined by a single layer of low columnar epithelium to cuboidal epithelium, and occasionally a squamous lining.
*   **Clinical:** May produce a palpable abdominal mass and can occasionally be associated with [[jaundice]] if they cause mechanical compression of the surrounding biliary structures.

#### 3. Polycystic Liver Disease
*   **Pathogenesis:** Often arises in association with [[autosomal dominant polycystic kidney disease]] (ADPKD).
*   **Gross Morphology:** The liver is massively enlarged and virtually replaced by numerous cysts of varying sizes, giving it a sponge-like appearance.
*   **Microscopy:** Cysts are lined by a single layer of flattened biliary epithelium and contain clear fluid. The intervening hepatic parenchyma is typically normal.
*   **Clinical:** Hepatomegaly is prominent, but liver function remarkably remains well-preserved without progression to cirrhosis.

#### 4. Congenital Hepatic Fibrosis
*   **Pathogenesis:** Results from incomplete involution of the embryonic ductal plate. It is heavily associated with [[autosomal recessive polycystic kidney disease]] (ARPKD).
*   **Morphology:**
    *   **Gross:** The liver is firm, enlarged, and has a diffusely nodular surface.
    *   **Microscopy:** Broad bands of fibrous connective tissue link the portal tracts (bridging fibrosis). These fibrous bands contain numerous abnormally shaped, branching bile ductules. Unlike cirrhosis, the intervening hepatic lobules maintain their normal architecture (lacking true regenerative nodules).
*   **Clinical:** Patients typically present in childhood or adolescence with signs of [[portal hypertension]], including splenomegaly and life-threatening bleeding from [[esophageal varices]].

#### 5. Caroli Disease and Caroli Syndrome
*   **Definition:** Characterized by segmental, non-obstructive, saccular or cylindrical dilatation of the larger intrahepatic bile ducts.
*   **Caroli Syndrome:** The term used when Caroli disease occurs in conjunction with congenital hepatic fibrosis.
*   **Clinical:** The altered biliary hemodynamics predispose the patient to biliary stasis, recurrent cholangitis, hepatic abscesses, and the formation of intrahepatic gallstones.

#### 6. Choledochal Cysts
*   **Definition:** Congenital cystic dilatations of the extrahepatic biliary tree (most commonly) or a combination of intra- and extrahepatic ducts.
*   **Clinical:** Presents classically in childhood with the triad of jaundice, [[Chronic abdominal pain|abdominal pain]], and a palpable abdominal mass.

### Summary of Fibropolycystic Lesions by Location

| Disease Entity | Level of Biliary Tree Affected | Key Histologic/Gross Feature |
| :--- | :--- | :--- |
| **Von Meyenburg Complex** | Small interlobular bile ducts | Microscopic, fibrous, duct-containing nodules |
| **Polycystic Liver Disease** | Medium intrahepatic ducts | Diffuse, large serous cysts replacing parenchyma |
| **Congenital Hepatic Fibrosis** | Interlobular bile ducts | Dense portal fibrosis with abnormal branching ductules |
| **Caroli Disease** | Large intrahepatic ducts | Segmental macroscopic ductal dilatation |
| **[[Choledochal Cyst]]** | Extrahepatic biliary tree | Cystic extrahepatic dilatation |

### Complications and Malignant Potential
A critical feature of the fibropolycystic disease spectrum is its association with malignant transformation.
*   These conditions (specifically fibrocystic disease of the biliary tree) are established precursors to **Cholangiocarcinoma**.
*   The underlying pathophysiology involves stasis of bile, which leads to recurrent bacterial infections, chronic inflammation, and ultimately the malignant degeneration of the biliary epithelium.

> [!warning] Diagram Alert
> flowchart showing the derivation of different fibropolycystic liver diseases mapped to the anatomical level of the biliary tree affected, from small intrahepatic ducts down to the extrahepatic bile duct

**Mnemonic** 
To remember the spectrum of Fibropolycystic Liver Diseases, use **C-C-P-V**:
*   **C** = **C**aroli Disease / **C**holedochal cysts (Large/Extrahepatic)
*   **C** = **C**ongenital hepatic fibrosis (Portal tract level)
*   **P** = **P**olycystic liver disease (Parenchymal cysts)
*   **V** = **V**on Meyenburg complexes (Microscopic hamartomas)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
