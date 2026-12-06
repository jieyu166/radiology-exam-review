"""Three topics transferred from batch 3; do not rerun after physician edits."""
from batch2_root_content import add,records,OUT,ROOT
import json,re
records.clear()
add('multiple-myeloma-vs-bone-metastasis','骨髓瘤 vs 骨轉移｜避免單徵象定論','DDx',[
 'MM：常以溶骨病灶或骨髓浸潤表現。',
 '轉移：可呈溶骨、硬化或混合，須整合原發癌病史。',
 'MM 骨掃描可能低估病灶；CT／MRI／PET 各有角色。',
 '椎弓根可被 MM 侵犯；不能以此單徵象排除。'],[
 'Imaging of Multiple Myeloma: Present and Future. https://pmc.ncbi.nlm.nih.gov/articles/PMC10780302/',
 'Imaging of bone metastasis: An update. https://pmc.ncbi.nlm.nih.gov/articles/PMC4553252/',
 'Current and future imaging modalities for multiple myeloma and its precursor states. https://pmc.ncbi.nlm.nih.gov/articles/PMC3518908/',
 'Spinal lesions: a comprehensive radiologic overview. https://pmc.ncbi.nlm.nih.gov/articles/PMC12245835/'],[[1],[2],[1,3],[4]],
 'Two columns of cutaway BONE BLOCKS, not complex vertebra. Left MM block several punched-out cavities and marrow infiltrative red areas. Right metastasis 3 small bone blocks side by side: lytic holes, dense ivory sclerotic trabeculae, mixed both. No skull scan, no literal cancer cells icon implying histologic diagnosis. Two wide lower caution cards. Fourth card text clearly states pedicle not absolute distinction but DO NOT draw vertebral pedicles to avoid anatomical error. All4exactcaptions prominent.',
 '原 concept 以「MM保留椎弓根」決定2017-294答案，與2025 overview可侵犯椎弓根的敘述相衝；2024 review亦僅將早期椎弓根侵犯稱偏向轉移的線索，不是MM不可能。請醫師回原題確認考試語境與答案。骨掃描10%及DWI/PET百分比不可跨研究直接排序，本圖未採。椎間盤／下頜骨的有無二分表與硬化絕對句亦未採。')

add('pip-soft-tissue-swelling-ddx','PIP 腫脹｜滑膜還是皮下軟組織？','DDx',[
 'RA／JIA：可由滑膜炎與關節周腫脹表現。',
 'Pachydermodactyly：PIP 側方皮膚／皮下增厚，典型無滑膜炎。',
 'US／MRI 協助定位滑膜、積液與皮下組織。',
 '沒有 X 光侵蝕，仍不能排除早期發炎性關節炎。'],[
 'Radiographic Findings of Inflammatory Arthritis and Mimics in the Hands. https://pmc.ncbi.nlm.nih.gov/articles/PMC9498090/',
 'The joints in juvenile idiopathic arthritis. https://pmc.ncbi.nlm.nih.gov/articles/PMC4444796/',
 'Pachydermodactyly presenting as juvenile idiopathic arthritis in an adolescent man. https://pmc.ncbi.nlm.nih.gov/articles/PMC7813309/',
 'Imaging of juvenile idiopathic arthritis. Part II: Ultrasonography and MRI. https://pmc.ncbi.nlm.nih.gov/articles/PMC5034018/'],[[1,2],[3],[3,4],[1,2]],
 'Two equal enlarged frontal cutaway PIP joints, just TWO phalangeal ends in each. Upper bone middle phalanx base, lower bone proximal phalanx head. Left inflammatory: coral thickened synovial lining INSIDE thin joint capsule around joint recesses, a little blue fluid, bone contours initially preserved. Right pachydermodactyly: clear joint gap and thin normal capsule, yellow-peach thickened skin/subcutaneous pads OUTSIDE capsule on both lateral sides, no red internal synovitis. Label 滑膜 and 皮下 correctly with endpoints. Do not draw erosions in left example because caution early disease may lack them. Bottom wide imaging and no-erosion caution cards. No clinical-age cutoff or treatment advice.',
 '原導讀把有骨侵蝕等同發炎、無侵蝕分到pachydermodactyly過度二分，與其早期關節炎段不一致。新圖以滑膜和皮下定位，不以正常X光排除RA/JIA；僅圖示鑑別線索，診斷仍整合症狀與檢驗。')

add('rheumatoid-arthritis-imaging','RA 影像｜滑膜炎、邊緣侵蝕與骨髓','單一疾病',[
 '常見分布：對稱 MCP、PIP 與腕關節。',
 '滑膜炎可造成 bare area 的邊緣性侵蝕。',
 'US／MRI 評估滑膜炎；MRI 可顯示骨髓水腫。',
 '骨髓水腫可預示後續侵蝕，並非 RA 專屬徵象。'],[
 'Radiographic Findings of Inflammatory Arthritis and Mimics in the Hands. https://pmc.ncbi.nlm.nih.gov/articles/PMC9498090/',
 'Rheumatoid arthritis: what do MRI and ultrasound show. https://pmc.ncbi.nlm.nih.gov/articles/PMC5392548/'],[[1],[1],[2],[2]],
 'Left simple paired HAND OUTLINES with exactly5fingers and thumbs outside, navy small circles at MCP knuckles, PIP middle finger joints and wrists; NO circles on distal DIP fingertip joints and no PIP on thumb. Keep hand anatomy tiny simple outline. Large center schematic two opposing joint bone ends with blue cartilage across central articulating surface, RED synovium within capsule along sides. Small erosion notch at peripheral BARE AREA just beyond cartilage edge under synovium, NOT central cartilage defect. Right bone marrow cutaway with muted coral edema under cortex, no arrows promising certain progression. Four exact short captions with last clearly caution. Teaching schematic no fake imaging.',
 '限周邊RA核心影像，不涵蓋頸椎穩定度或完整診斷準則。原稿US與CE-MRI效能一概相同／MRI永遠最佳的措辭受部位及技術影響，本圖只說各自可見的組織。BME是風險訊號非必然發生侵蝕，亦非RA專屬。')
if __name__=='__main__':
    for r in records:
        p=ROOT/f'vault/summary-graphics/briefs/msk-{r["slug"]}.md'
        if p.exists():
            t=p.read_text(encoding='utf-8')
            if re.search(r'^status: pending[^\n]*',t,re.M):p.write_text(re.sub(r'^status: pending[^\n]*','status: pending',t,flags=re.M),encoding='utf-8')
    (OUT/'batch3-root-content.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
