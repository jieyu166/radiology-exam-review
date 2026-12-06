from build_briefs import write_briefs
LAST={
'als-imaging':('ALS：MRI提示徵象','單一疾病','三個解剖位置：舌肌、運動皮質、皮質脊髓束',[
'Bright tongue：舌肌T1高訊號。[^1]','機轉：慢性去神經後脂肪取代。[^1]','Motor band：precentral cortex於T2／SWI低訊號。[^1]','CST：皮質脊髓束T2／FLAIR高訊號。[^1]']),
'angioinvasive-aspergillosis':('Angioinvasive aspergillosis','單一疾病','免疫低下情境＋周邊擴散受限、出血與血管侵犯示意',[
'宿主：免疫低下、嗜中性球低下或移植等情境。[^1]','強化：可微弱或不規則，受免疫反應影響。[^1]','T2／SWI：周邊低訊號可與出血／真菌元素相關。[^1]','DWI：受限可異質、周邊或環狀，與化膿性膿瘍不同。[^1]','血管侵犯：可造成梗塞、黴菌性動脈瘤及出血。[^1]']),
'carotid-cavernous-fistula':('Carotid–cavernous fistula','單一疾病','ICA與海綿竇關係＋SOV前向引流示意',[
'Direct type A：ICA海綿竇段直接連通海綿竇，高流量。[^1][^4]','Indirect type B／C／D：低流量硬腦膜AVF。[^1]','前向引流：經眼靜脈，可見眼球突出、結膜水腫。[^3][^4]','CN VI：緊鄰ICA、常受累，可引起複視。[^2][^4]']),
'cerebral-cavernous-malformation':('Cerebral cavernous malformation','單一疾病','爆米花混雜核心＋低訊號環；旁置SWI與微弱強化提示',[
'典型核心：popcorn／桑椹狀，T1／T2混雜訊號。[^1][^2]','外環：完整低訊號hemosiderin rim。[^1][^2]','SWI／GRE：blooming；SWI有助偵測微小與多發病灶。[^1][^3]','血管攝影：低流量、angiographically occult。[^2][^4]','強化：可微弱或無強化；不是絕對不強化。[^1]','合併：注意相鄰DVA。[^1][^5][^6]']),
'cerebral-proliferative-angiopathy':('CPA vs AVM','DDx','同尺度兩欄：廣泛疏散血管夾腦組織 vs compact nidus',[
'CPA：廣泛血管叢，夾雜正常腦實質。[^1]','CPA：跨多個血管區，無明確nidus，可有transdural supply。[^1]','AVM：compact nidus，無正常腦組織夾雜。[^1]','CPA：常以頭痛、癲癇表現，較少以出血起病。[^1]']),
'neurofibromatosis-type-1':('NF1：典型影像關聯','單一疾病','視路、蝶骨與周邊神經三格，底部典型NF2比較',[
'視路：optic nerve glioma。[^1]','骨骼：sphenoid dysplasia。[^1]','神經：神經根與plexiform neurofibroma。[^1]','鑑別：雙側vestibular schwannoma典型屬NF2，不是NF1典型發現。[^1]']),
'parathyroid-adenoma':('Parathyroid adenoma：US','單一疾病','甲狀腺後方橢圓低回音結節；單一極性血管與周邊血流',[
'外觀：典型均質低回音、橢圓形腫塊。[^1][^2]','位置：常在甲狀腺後方，薄高回音界面分隔。[^1][^2]','Doppler：polar feeding vessel及周邊／病灶周圍血流。[^1][^2]','臨床：多與原發性副甲狀腺亢進相關。[^1]']),
'pilocytic-astrocytoma':('Pilocytic astrocytoma','單一疾病','小腦囊與壁結節大圖，突出強化結節與ADC',[
'族群／位置：兒童常見，無NF1時常在小腦；NF1相關者常在視路。[^1]','經典形態：囊狀腫塊＋強化壁結節。[^1][^2]','腫瘤成分：壁結節是腫瘤；囊壁多不強化，部分可強化。[^1][^2]','MRI：擴散度增加，ADC較亮；周圍水腫通常輕微。[^1]']),
'psp-imaging-signs':('PSP：中腦萎縮徵象','單一疾病','矢狀中腦輪廓與軸位被蓋兩圖；不畫診斷門檻',[
'矢狀：hummingbird／penguin sign。[^1][^2]','輪廓：中腦上緣由上凸變平或凹，上丘變薄。[^1][^2]','軸位：morning-glory／Mickey-Mouse sign，被蓋外側緣凹陷。[^1][^2]','量化：可用midbrain–pons面積比或MRPI輔助。[^1]']),
'remote-cerebellar-hemorrhage':('Remote cerebellar hemorrhage','單一疾病','術後情境＋小腦葉層斑馬狀出血，不標為良性保證',[
'情境：可在幕上開顱或脊椎手術後出現。[^1]','機轉：CSF低容積、小腦下垂與靜脈性出血相關。[^1]','Zebra sign：血液沿小腦folia呈條紋分布。[^1]','分布：可同側、對側、雙側或侷限蚓部。[^1]']),
'second-impact-syndrome':('Second-impact syndrome','單一疾病','首次外傷未恢復→再次外傷→不成比例腦腫脹三格',[
'情境：首次頭部外傷症狀尚未緩解，再次受到頭部外傷。[^1]','影像：充血性腦腫脹、腦疝與疝後缺血。[^1]','線索：薄SDH可伴不成比例的嚴重中線偏移／腫塊效應。[^1]','後果：可有災難性腦腫脹、永久失能或死亡。[^1]']),
'solitary-fibrous-tumor-hemangiopericytoma':('Dural mass：SFT vs meningioma','DDx','兩欄硬腦膜附著與鄰骨變化示意；使用typical比較不寫絕對排除',[
'SFT：窄硬腦膜附著、flow voids、明顯強化。[^1]','SFT：可見鄰近骨侵蝕。[^1]','Meningioma：典型為廣基硬腦膜附著。[^1]','Meningioma：典型可見hyperostosis及腫瘤內鈣化。[^1]'])
}
if __name__=='__main__':write_briefs(LAST)
