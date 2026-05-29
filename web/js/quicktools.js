/**
 * ComfyUI-QuickUseTools 前端扩展
 *
 * 为自定义节点提供前端交互支持
 * 此文件是模板，可以根据需要扩展功能
 */

// 注册自定义节点类型
(function() {
    // 快速图像调整大小节点
    registerCustomNode("quick_image_resize", {
        // 可以添加自定义的前端行为
        onNodeCreated: function(node) {
            console.log("QuickImageResize 节点已创建");
        }
    });

    // 批处理节点
    registerCustomNode("quick_batch_process", {
        onNodeCreated: function(node) {
            console.log("QuickBatchProcess 节点已创建");
        }
    });

    // 条件路由节点
    registerCustomNode("quick_conditional_route", {
        onNodeCreated: function(node) {
            console.log("QuickConditionalRoute 节点已创建");
        }
    });
})();

// 工具函数
function registerCustomNode(nodeType, config) {
    // 这里可以添加节点注册逻辑
    // 当 ComfyUI 加载节点时的处理
    if (typeof app !== 'undefined' && app.registerExtension) {
        app.registerExtension({
            name: "ComfyUI.QuickUseTools." + nodeType,
            beforeRegisterNodeDef: function(nodeType, nodeData, app) {
                if (nodeData.name === nodeType && config.onNodeCreated) {
                    // 节点创建时的回调
                    config.onNodeCreated(nodeData);
                }
            }
        });
    }
}

// 导出模块（如果使用模块系统）
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        registerCustomNode: registerCustomNode
    };
}
